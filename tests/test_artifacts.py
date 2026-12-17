"""Reusing public records must require matching local resources."""
import pytest
from hyperhyperllm import study, networks


def test_release_includes_only_designated_checkpoint_steps():
    from hyperhyperllm.release import checkpoint_digests

    record = {"sha256": "final", "checkpoints": {"0": "start", "256": "private", "1024": "early"}}
    for rid, run in study.RUNS.items():
        published = checkpoint_digests({**run, "train": record})
        expected = {"model.safetensors": "final"}
        if rid in {"02", "06", "10", "15", "16", "17", "18"} or "74" <= rid <= "81" or "46" <= rid <= "51":
            expected["step-0.safetensors"] = "start"
        if rid in {"15", "16", "17", "18"}:
            expected["step-1024.safetensors"] = "early"
        assert published == expected


def test_archived_without_private_checkpoint(tmp_path,monkeypatch):
    r=study.RUNS["01"]
    monkeypatch.setattr(networks,"HOME",tmp_path)
    with pytest.raises(FileNotFoundError,match="HH_RESULTS"):
        networks.verify(r)


def test_changed_export_and_parent_step(tmp_path,monkeypatch):
    r=study.RUNS["01"]
    for key in ("HOME","DATA","RESULTS"):
        monkeypatch.setattr(networks,key,tmp_path)
    path=networks.directory(r)
    study.save(path/"run.json",r)
    (path/"model.safetensors").write_bytes(b"trained")
    (path/"step-0.safetensors").write_bytes(b"initial")
    data={"tokenizer":{"sha256":"abc"},"splits":{"test":{"sha256":"def","story_ids_sha256":"xyz"}}}
    for key in ("data","manifest"):
        study.save(tmp_path/(key+".json"),data)
    study.save(tmp_path/"01/train.json",dict(id="01",config=r,manifest=study.manifest_digest(data),
        updates=study.steps(r),sha256=study.digest(path/"model.safetensors"),
        checkpoints={"0":study.digest(path/"step-0.safetensors")}))
    networks.verify(r)
    networks.verify(r,0)
    for step,file in [(None,"model"),(0,"step-0")]:
        (path/(file+".safetensors")).write_bytes(b"replaced")
        with pytest.raises(ValueError):
            networks.verify(r,step)


def test_training_deadline(monkeypatch):
    monkeypatch.setenv("HH_DEADLINE","1")
    with pytest.raises(TimeoutError):
        study.check_budget()


def test_archived_failure_is_resolved_by_completed_stage(tmp_path):
    path=tmp_path/"failure.json"
    study.save(path,[{"stage":"train"}])
    assert study.unresolved(tmp_path)
    study.save(tmp_path/"train.json",{"id":"03"})
    assert not study.unresolved(tmp_path)
    study.save(path,[{"stage":"train"},{"stage":"eval"}])
    assert study.unresolved(tmp_path)
    study.save(tmp_path/"eval.json",{"id":"03"})
    assert not study.unresolved(tmp_path)


def test_live_reader_temporarily_blocks_rename(tmp_path,monkeypatch):
    """Simulate a Windows dashboard poll colliding with an atomic update."""
    path=tmp_path/"live.json"
    study.save(path,{"step":1})
    replace=study.Path.replace
    reads=[]
    def competing_reader(src,dst):
        reads.append(study.read(dst))
        if len(reads)<3:
            raise PermissionError("open handle")
        return replace(src,dst)
    monkeypatch.setattr(study.Path,"replace",competing_reader)
    study.save(path,{"step":2})
    assert reads==[{"step":1}]*3
    assert study.read(path)=={"step":2}


def test_large_eligibility():
    from hyperhyperllm.release import eligible
    log=dict(history=[{"dev_loss":7.},{"dev_loss":4.}],hardware={"vram_gib":1.1},seconds=90)
    assert eligible(log,6,4000)
    assert not eligible(log,1,4000)
    assert not eligible(log,6,300)
    log["history"][-1]["dev_loss"]=float("nan")
    assert not eligible(log,6,4000)
