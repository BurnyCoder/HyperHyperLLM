"""Private event logging and sampled hardware telemetry. Never publish raw logs."""
import contextlib
import os
import threading
import time

import psutil
import torch

from .study import LOGS, now, save

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def log(message):
    """Append whole messages synchronously so prompts survive a restart."""
    LOGS.mkdir(exist_ok=True)
    line=f"{now()} {message}"
    print(line,flush=True)
    with (LOGS / (now()[:10]+".log")).open("a",encoding="utf-8") as f:
        f.write(line+"\n")


def sync():
    if DEVICE.type=="cuda":
        torch.cuda.synchronize()


class Monitor:
    """NVML board metrics are device-wide. PyTorch peaks are allocator-specific."""
    def __init__(self):
        self.process=psutil.Process(os.getpid())
        self.halt=threading.Event()
        self.start=self.prev=time.monotonic()
        self.nv=None
        if DEVICE.type=="cuda":
            torch.cuda.reset_peak_memory_stats()
            try:
                import pynvml as nv
                nv.nvmlInit()
                self.handle=nv.nvmlDeviceGetHandleByIndex(torch.cuda.current_device())
                self.nv=nv
            except Exception as exc:
                log(f"NVML unavailable, allocator metrics only: {exc}")
        self.n=0
        self.latest={}
        self.peaks={}
        self.sums={}
        self.kwh=0.
        self.sample()
        self.thread=threading.Thread(target=self.run,daemon=True)
        self.thread.start()

    def sample(self):
        stamp=time.monotonic()
        tb=2**30
        rss=self.process.memory_info().rss
        for child in self.process.children(recursive=True):
            with contextlib.suppress(psutil.Error):
                rss+=child.memory_info().rss
        x={"cpu_pct":psutil.cpu_percent(),"ram_gib":rss/tb,
           "available_gib":psutil.virtual_memory().available/tb}
        if DEVICE.type=="cuda":
            x.update(vram_gib=torch.cuda.max_memory_allocated()/tb,
                     reserved_gib=torch.cuda.max_memory_reserved()/tb)
        if self.nv:
            nv,h=self.nv,self.handle
            for key,fn in {
                "gpu_pct":lambda:nv.nvmlDeviceGetUtilizationRates(h).gpu,
                "device_gib":lambda:nv.nvmlDeviceGetMemoryInfo(h).used/tb,
                "temp_c":lambda:nv.nvmlDeviceGetTemperature(h,nv.NVML_TEMPERATURE_GPU),
                "clock_mhz":lambda:nv.nvmlDeviceGetClockInfo(h,nv.NVML_CLOCK_SM),
                "watts":lambda:nv.nvmlDeviceGetPowerUsage(h)/1000,
            }.items():
                with contextlib.suppress(nv.NVMLError):
                    x[key]=fn()
        self.kwh+=x.get("watts",0)*(stamp-self.prev)/3600000
        self.prev=stamp
        self.latest={k:round(v,5) for k,v in x.items()}
        self.n+=1
        for k,v in x.items():
            self.peaks[k]=max(self.peaks.get(k,0),v)
            self.sums[k]=self.sums.get(k,0)+v
        path=LOGS / "hardware.jsonl"
        path.parent.mkdir(exist_ok=True)
        import json
        with path.open("a",encoding="utf-8") as f:
            f.write(json.dumps({"time":now(),**self.latest})+"\n")

    def run(self):
        while not self.halt.wait(2):
            self.sample()

    def finish(self):
        self.halt.set()
        self.thread.join()
        self.sample()
        d={k:round((v if k.endswith("gib") or k=="temp_c" else self.sums[k]/self.n),5)
           for k,v in self.peaks.items() if k!="available_gib"}
        if "watts" in self.sums:
            d["board_kwh"]=self.kwh
        return d


def live(r,history,monitor,examples,updates,message):
    from .study import name
    row=history[-1]
    elapsed=row["elapsed"]
    save(LOGS/"live.json",{"time":now(),"id":r["id"],"name":name(r),"updates":updates,
        **row,"eta":elapsed*(updates-row["step"])/max(1,row["step"]),
        "hardware":monitor.latest,"examples":examples,"history":history,"log":[message]})
