# Experiments

[Design and definitions](../plan.md) · [Registered objectives](../preregistration.md)

**Main prompt test. At the registered learning rate, all three neural baselines beat HyperHyperLLM on every seed.** The comparison includes one generator, a direct Transformer and a direct Transformer with matched starting weights. [Protocol](../preregistration.md)

On the first seed, raising only HyperHyperLLM’s peak learning rate from 0.001 to 0.002 lowered its loss from 3.0743 to 2.7722, beating the baselines at their original 0.001 settings (exploratory, scored on test). When the four primary arms later received equal development-set learning-rate tuning, all three baselines again beat HyperHyperLLM. [Learning-rate comparison](../reviews/10-sensitivity.md)

**82/82 trained · 82 models evaluated · 199/199 scheduled evaluations completed.** We also evaluated one additional model at a larger scale. Recorded training 593.03 min and evaluation 38.25 min. All runs used local hardware with no GPU rental fees.

**[Learning-rate tuning amendment](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning.md): 65/65 trained · 65 evaluated · 0 failed.** Recorded training 61.89 min and evaluation 7.50 min.

**[Grid extension](https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning-extension.md): 17/24 trained · 7 not needed under the rung-2 rule · 0 failed.** Recorded training 18.51 min.

|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|01|HyperHyperLLM prompt|0|evaluated|3.074|21.635|0.338|1.06|28.30|0.53|17.09|2.19|
|02|Direct Transformer|0|evaluated|2.926|18.646|0.363|0.81|10.23|0.15|20.14|1.78|
|03|Direct · matched|0|evaluated|2.898|18.140|0.369|0.82|11.17|0.15|18.59|1.78|
|04|HyperLLM prompt|0|evaluated|3.037|20.845|0.343|0.78|23.04|0.36|20.28|2.18|
|05|HyperHyperLLM prompt|1|evaluated|3.033|20.759|0.347|1.05|28.55|0.53|23.62|2.18|
|06|Direct Transformer|1|evaluated|2.918|18.497|0.364|0.70|9.82|0.15|18.99|1.78|
|07|Direct · matched|1|evaluated|2.865|17.553|0.376|0.83|7.12|0.15|20.77|1.78|
|08|HyperLLM prompt|1|evaluated|2.978|19.651|0.358|0.93|18.66|0.36|21.51|2.18|
|09|HyperHyperLLM prompt|2|evaluated|3.069|21.522|0.339|0.95|28.33|0.53|19.32|2.18|
|10|Direct Transformer|2|evaluated|2.908|18.311|0.367|0.78|12.16|0.15|23.90|1.78|
|11|Direct · matched|2|evaluated|2.887|17.945|0.372|0.82|7.23|0.15|19.58|1.78|
|12|HyperLLM prompt|2|evaluated|3.025|20.585|0.348|0.90|18.86|0.36|19.49|2.18|
|13|HyperHyperLLM prompt LR 0.0005|0|evaluated|3.422|30.630|0.286|0.82|36.96|0.53|17.35|2.18|
|14|HyperHyperLLM prompt LR 0.002|0|evaluated|2.772|15.994|0.389|0.79|36.44|0.53|14.98|2.18|
|15|HN ← 02|0|evaluated|2.926|18.652|0.363|0.28|7.50|0.05|23.63|1.67|
|16|HN ← 06|0|evaluated|2.969|19.467|0.353|0.40|10.62|0.05|22.95|1.67|
|17|HN ← 10|0|evaluated|2.960|19.290|0.356|0.36|11.00|0.05|26.02|1.67|
|18|HHN ← 15,16,17|0|evaluated|3.848|46.910|0.231|0.45|11.87|0.07|25.05|1.67|
|19|HN ← 02 mse|0|evaluated|2.927|18.668|0.363|0.31|12.45|0.05|32.87|1.70|
|20|HN ← 06 mse|0|evaluated|2.978|19.648|0.353|0.33|10.09|0.05|23.55|1.70|
|21|HN ← 10 mse|0|evaluated|2.970|19.488|0.353|0.33|8.82|0.05|16.90|1.70|
|22|HHN ← 19,20,21|0|evaluated|3.560|35.165|0.260|0.42|12.14|0.07|21.80|1.67|
|23|HHN ← 15,16,17 mse|0|evaluated|3.615|37.159|0.256|0.40|10.08|0.07|30.28|1.70|
|24|HN ← 02 cosine|0|evaluated|2.926|18.652|0.363|0.53|12.59|0.05|33.26|1.86|
|25|HN ← 06 cosine|0|evaluated|2.965|19.392|0.353|0.39|6.69|0.05|21.09|1.86|
|26|HN ← 10 cosine|0|evaluated|2.954|19.179|0.358|0.49|9.56|0.05|40.30|1.86|
|27|HHN ← 24,25,26|0|evaluated|3.845|46.774|0.228|0.34|9.50|0.07|19.95|1.67|
|28|HHN ← 15,16,17 cosine|0|evaluated|3.821|45.634|0.232|0.44|9.14|0.07|24.44|1.86|
|29|HN ← 02 width 128|0|evaluated|2.926|18.649|0.363|0.27|5.67|0.05|14.96|1.67|
|30|HN ← 06 width 128|0|evaluated|2.934|18.804|0.360|0.31|7.36|0.05|29.73|1.67|
|31|HN ← 10 width 128|0|evaluated|2.925|18.639|0.364|0.25|5.56|0.05|12.67|1.67|
|32|HHN ← 29,30,31|0|evaluated|4.099|60.278|0.209|0.32|5.73|0.07|11.24|1.67|
|33|HHN ← 15,16,17 width 128|0|evaluated|3.509|33.413|0.267|0.32|9.73|0.08|10.92|1.67|
|34|HN ← 02 chunk 64|0|evaluated|5.217|184.289|0.075|0.25|4.67|0.04|12.98|1.67|
|35|HN ← 06 chunk 64|0|evaluated|5.152|172.727|0.073|0.29|4.00|0.04|17.95|1.67|
|36|HN ← 10 chunk 64|0|evaluated|5.401|221.735|0.068|0.31|7.18|0.04|24.61|1.67|
|37|HHN ← 34,35,36|0|evaluated|5.937|378.738|0.046|0.29|5.60|0.05|19.40|1.67|
|38|HHN ← 15,16,17 chunk 64|0|evaluated|8.531|5068.290|0.001|0.28|7.30|0.05|18.56|1.67|
|39|HHN ← 15|0|evaluated|2.949|19.078|0.359|0.33|9.09|0.05|24.62|1.67|
|40|HHN ← 16|0|evaluated|4.094|59.988|0.184|0.25|5.89|0.05|14.90|1.67|
|41|HHN ← 17|0|evaluated|3.810|45.145|0.210|0.31|11.18|0.05|26.53|1.67|
|42|HHN ← 15,16|0|evaluated|3.199|24.506|0.318|0.29|10.00|0.06|21.94|1.67|
|43|HHN ← 15,17|0|evaluated|3.116|22.553|0.327|0.30|9.40|0.06|18.25|1.67|
|44|HHN ← 16,17|0|evaluated|4.437|84.528|0.151|0.29|9.80|0.06|16.79|1.67|
|45|HHN ← 15,16,17 early|0|evaluated|3.501|33.145|0.262|0.30|7.80|0.07|11.85|1.67|
|46|HN ← 02|10|evaluated|2.968|19.452|0.355|0.29|4.10|0.05|17.49|1.67|
|47|HN ← 06|11|evaluated|2.972|19.522|0.352|0.30|4.40|0.05|22.88|1.67|
|48|HN ← 10|12|evaluated|2.953|19.169|0.357|0.29|5.00|0.05|19.05|1.67|
|49|HHN ← 46,47,48|0|evaluated|3.891|48.970|0.212|0.43|10.86|0.07|22.14|1.67|
|50|HHN ← 15,16,17|1|evaluated|4.033|56.411|0.208|0.43|12.14|0.07|25.71|1.67|
|51|HHN ← 15,16,17|2|evaluated|4.093|59.943|0.206|0.36|7.08|0.07|17.29|1.67|
|52|HyperHyperLLM static|0|evaluated|3.082|21.793|0.338|0.90|12.43|0.16|21.52|1.95|
|53|HyperLLM static|0|evaluated|3.024|20.566|0.345|0.87|13.74|0.15|23.16|1.95|
|54|HyperHyperLLM static|1|evaluated|3.037|20.837|0.347|0.93|7.24|0.16|20.53|1.95|
|55|HyperLLM static|1|evaluated|2.959|19.282|0.361|0.89|6.71|0.15|20.18|1.95|
|56|HyperHyperLLM static|2|evaluated|3.071|21.560|0.339|0.78|8.68|0.16|15.40|1.95|
|57|HyperLLM static|2|evaluated|3.005|20.191|0.350|0.76|7.79|0.15|16.57|1.95|
|58|HyperHyperLLM static LR 0.0005|0|evaluated|3.411|30.306|0.288|0.69|9.23|0.16|15.61|1.95|
|59|HyperHyperLLM static LR 0.002|0|evaluated|2.780|16.125|0.387|0.69|9.77|0.16|15.31|1.95|
|60|HyperHyperLLM token|0|evaluated|3.006|20.208|0.356|74.37|40.07|0.55|22.48|2.20|
|61|HyperLLM token|0|evaluated|2.959|19.279|0.362|69.03|23.06|0.38|22.33|2.20|
|62|HyperHyperLLM token|1|evaluated|2.970|19.490|0.363|86.11|30.84|0.55|13.73|2.20|
|63|HyperLLM token|1|evaluated|2.927|18.665|0.369|61.33|24.88|0.38|15.42|2.20|
|64|HyperHyperLLM token|2|evaluated|2.998|20.049|0.357|64.79|41.26|0.55|15.15|2.21|
|65|HyperLLM token|2|evaluated|2.967|19.435|0.361|60.08|25.22|0.38|15.25|2.20|
|66|HyperHyperLLM token LR 0.0005|0|evaluated|3.343|28.305|0.306|63.65|42.02|0.55|17.13|2.20|
|67|HyperHyperLLM token LR 0.002|0|evaluated|2.731|15.346|0.400|63.98|42.00|0.55|16.72|2.21|
|68|HyperHyperLLM prompt dense|0|evaluated|2.445|11.526|0.448|2.01|22.44|1.04|17.62|2.22|
|69|HyperLLM prompt dense|0|evaluated|2.439|11.467|0.450|1.66|10.06|0.41|10.91|2.20|
|70|HyperHyperLLM prompt dense|1|evaluated|2.462|11.725|0.445|1.81|26.87|1.04|7.96|2.21|
|71|HyperLLM prompt dense|1|evaluated|2.426|11.311|0.453|1.60|12.92|0.41|8.03|2.20|
|72|HyperHyperLLM prompt dense|2|evaluated|2.444|11.522|0.448|1.74|23.62|1.04|8.38|2.21|
|73|HyperLLM prompt dense|2|evaluated|2.429|11.353|0.450|1.64|12.84|0.41|14.75|2.20|
|74|HN ← 02 code seed 1|0|evaluated|2.977|19.624|0.351|0.38|10.46|0.05|19.29|1.67|
|75|HN ← 06 code seed 1|0|evaluated|2.918|18.501|0.364|0.35|11.58|0.05|33.04|1.67|
|76|HN ← 10 code seed 1|0|evaluated|2.962|19.328|0.354|0.31|10.18|0.05|20.79|1.67|
|77|HN ← 02 code seed 2|0|evaluated|2.968|19.454|0.354|0.31|10.55|0.05|23.04|1.67|
|78|HN ← 06 code seed 2|0|evaluated|2.965|19.401|0.354|0.32|10.45|0.05|23.99|1.67|
|79|HN ← 10 code seed 2|0|evaluated|2.911|18.381|0.366|0.35|10.58|0.05|18.28|1.67|
|80|HHN ← 15,16,17 code roll +1|0|evaluated|4.143|62.983|0.208|0.43|12.36|0.07|18.57|1.67|
|81|HHN ← 15,16,17 code roll +2|0|evaluated|4.234|69.002|0.190|0.44|12.53|0.07|24.21|1.67|
|L01|HyperHyperLLM prompt large|0|evaluated|2.520|12.432|0.438|5.24|32.74|0.64|24.75|2.12|
|L02|HyperHyperLLM static large|0|not selected|—|—|—|—|—|—|—|—|
|L03|HyperHyperLLM token large|0|not selected|—|—|—|—|—|—|—|—|
|82|HyperHyperLLM prompt LR 0.002 · repeat of 14|0|evaluated|2.772|15.994|0.389|0.92|29.48|0.53|16.72|2.15|
|83|HyperLLM prompt LR 0.002|0|evaluated|2.718|15.150|0.399|0.82|20.92|0.36|17.32|2.15|
|84|Direct Transformer LR 0.002|0|evaluated|2.661|14.313|0.410|0.78|7.52|0.15|21.09|1.75|
|85|Direct · matched LR 0.002|0|evaluated|2.659|14.276|0.408|0.79|7.40|0.15|21.06|1.75|
|86|HyperHyperLLM prompt LR 0.002|1|evaluated|2.755|15.728|0.393|0.93|30.52|0.53|22.13|2.15|
|87|HyperLLM prompt LR 0.002|1|evaluated|2.691|14.740|0.408|0.84|20.31|0.36|18.96|2.15|
|88|Direct Transformer LR 0.002|1|evaluated|2.670|14.436|0.407|0.78|7.58|0.15|20.49|1.75|
|89|Direct · matched LR 0.002|1|evaluated|2.641|14.026|0.413|0.71|8.73|0.15|18.45|1.75|
|90|HyperHyperLLM prompt LR 0.002|2|evaluated|2.767|15.906|0.391|0.97|30.67|0.53|23.73|2.15|
|91|HyperLLM prompt LR 0.002|2|evaluated|2.722|15.210|0.399|0.79|23.36|0.36|20.26|2.15|
|92|Direct Transformer LR 0.002|2|evaluated|2.655|14.227|0.411|0.75|8.09|0.15|17.74|1.75|
|93|Direct · matched LR 0.002|2|evaluated|2.643|14.057|0.413|0.70|8.36|0.15|17.14|1.75|
|94|HyperHyperLLM prompt LR 0.004|0|evaluated|2.546|12.752|0.429|0.88|32.39|0.53|17.50|2.15|
|95|HyperLLM prompt LR 0.004|0|evaluated|2.488|12.038|0.441|0.83|19.58|0.36|22.18|2.15|
|96|Direct Transformer LR 0.004|0|evaluated|2.486|12.010|0.439|0.68|8.05|0.15|17.56|1.75|
|97|Direct · matched LR 0.004|0|evaluated|2.482|11.968|0.440|0.76|7.92|0.15|21.55|1.75|
|98|HyperHyperLLM prompt LR 0.004|1|evaluated|2.556|12.887|0.428|0.87|26.44|0.53|16.11|2.15|
|99|HyperLLM prompt LR 0.004|1|evaluated|2.505|12.248|0.438|0.84|20.54|0.36|20.48|2.15|
|100|Direct Transformer LR 0.004|1|evaluated|2.468|11.793|0.443|0.73|7.87|0.15|20.95|1.75|
|101|Direct · matched LR 0.004|1|evaluated|2.486|12.013|0.440|0.65|8.62|0.15|15.61|1.75|
|102|HyperHyperLLM prompt LR 0.004|2|evaluated|2.557|12.901|0.426|0.92|31.83|0.53|27.04|2.15|
|103|HyperLLM prompt LR 0.004|2|evaluated|2.514|12.360|0.437|0.89|21.04|0.36|27.41|2.15|
|104|Direct Transformer LR 0.004|2|evaluated|2.486|12.011|0.441|0.69|9.14|0.15|20.17|1.75|
|105|Direct · matched LR 0.004|2|evaluated|2.485|12.004|0.441|0.68|9.29|0.15|18.42|1.75|
|106|HyperHyperLLM prompt LR 0.008|0|evaluated|2.471|11.837|0.442|0.89|35.39|0.53|24.13|2.15|
|107|HyperLLM prompt LR 0.008|0|evaluated|2.390|10.919|0.458|0.72|23.43|0.36|18.57|2.15|
|108|Direct Transformer LR 0.008|0|evaluated|2.399|11.010|0.455|0.73|9.22|0.15|23.28|1.75|
|109|Direct · matched LR 0.008|0|evaluated|2.392|10.930|0.455|0.87|6.96|0.15|16.21|1.75|
|110|HyperHyperLLM prompt LR 0.008|1|evaluated|2.473|11.861|0.440|0.88|35.71|0.53|22.71|2.15|
|111|HyperLLM prompt LR 0.008|1|evaluated|2.401|11.039|0.454|0.87|21.26|0.36|21.77|2.15|
|112|Direct Transformer LR 0.008|1|evaluated|2.381|10.815|0.458|0.65|9.57|0.15|18.18|1.75|
|113|Direct · matched LR 0.008|1|evaluated|2.397|10.995|0.455|0.70|10.86|0.15|19.85|1.75|
|114|HyperHyperLLM prompt LR 0.008|2|evaluated|2.469|11.814|0.442|0.90|35.86|0.53|20.31|2.15|
|115|HyperLLM prompt LR 0.008|2|evaluated|2.393|10.947|0.457|0.83|21.77|0.36|25.02|2.15|
|116|Direct Transformer LR 0.008|2|evaluated|2.397|10.990|0.454|0.71|9.45|0.15|20.98|1.75|
|117|Direct · matched LR 0.008|2|evaluated|2.389|10.899|0.456|0.73|10.70|0.15|23.98|1.75|
|118|HyperHyperLLM prompt LR 0.016|0|evaluated|2.539|12.661|0.427|1.02|30.50|0.53|32.87|2.15|
|119|HyperLLM prompt LR 0.016|0|evaluated|2.388|10.895|0.455|0.97|19.93|0.36|31.72|2.15|
|120|Direct Transformer LR 0.016|0|evaluated|2.363|10.621|0.461|1.04|8.44|0.15|44.21|1.75|
|121|Direct · matched LR 0.016|0|evaluated|2.356|10.551|0.461|0.92|8.86|0.15|32.02|1.75|
|122|HyperHyperLLM prompt LR 0.016|1|evaluated|2.525|12.496|0.429|0.96|33.13|0.53|21.23|2.15|
|123|HyperLLM prompt LR 0.016|1|evaluated|2.381|10.811|0.458|0.81|22.20|0.36|18.55|2.15|
|124|Direct Transformer LR 0.016|1|evaluated|2.351|10.500|0.462|0.81|9.52|0.15|25.34|1.75|
|125|Direct · matched LR 0.016|1|evaluated|2.378|10.781|0.459|0.74|9.78|0.15|19.13|1.75|
|126|HyperHyperLLM prompt LR 0.016|2|evaluated|2.534|12.605|0.429|0.96|33.57|0.53|21.01|2.15|
|127|HyperLLM prompt LR 0.016|2|evaluated|2.389|10.905|0.456|0.83|23.50|0.36|20.08|2.15|
|128|Direct Transformer LR 0.016|2|evaluated|2.377|10.772|0.457|0.82|9.27|0.15|25.59|1.75|
|129|Direct · matched LR 0.016|2|evaluated|2.373|10.732|0.458|0.90|9.70|0.15|28.43|1.75|
|130|HyperHyperLLM static LR 0.002|0|evaluated|2.780|16.125|0.387|1.05|14.66|0.16|41.12|1.92|
|131|HyperLLM static LR 0.002|0|evaluated|2.721|15.191|0.399|0.96|8.93|0.15|34.93|1.92|
|132|HyperHyperLLM static LR 0.004|0|evaluated|2.541|12.690|0.430|1.06|9.00|0.16|49.37|1.92|
|133|HyperLLM static LR 0.004|0|evaluated|2.489|12.044|0.440|1.04|8.12|0.15|62.73|1.92|
|134|HyperHyperLLM static LR 0.008|0|evaluated|2.477|11.908|0.441|1.06|8.12|0.16|33.77|1.92|
|135|HyperLLM static LR 0.008|0|evaluated|2.391|10.924|0.456|0.82|9.88|0.15|20.95|1.92|
|136|HyperHyperLLM static LR 0.016|0|evaluated|2.555|12.866|0.424|0.91|8.93|0.16|28.86|1.92|
|137|HyperLLM static LR 0.016|0|evaluated|2.374|10.737|0.459|0.95|9.10|0.15|26.72|1.92|
|138|HyperHyperLLM prompt dense LR 0.00025|0|evaluated|2.886|17.915|0.369|1.96|25.15|1.04|30.08|2.18|
|139|HyperLLM prompt dense LR 0.00025|0|evaluated|2.828|16.907|0.378|1.72|12.19|0.41|29.73|2.17|
|140|HyperHyperLLM prompt dense LR 0.0005|0|evaluated|2.589|13.323|0.421|1.84|24.00|1.04|26.00|2.18|
|141|HyperLLM prompt dense LR 0.0005|0|evaluated|2.571|13.079|0.426|1.56|14.47|0.41|18.77|2.17|
|142|HyperHyperLLM prompt dense LR 0.002|0|evaluated|2.385|10.858|0.460|1.80|24.24|1.04|21.05|2.18|
|143|HyperLLM prompt dense LR 0.002|0|evaluated|2.385|10.857|0.458|1.62|14.24|0.41|18.74|2.17|
|144|HyperHyperLLM prompt dense LR 0.004|0|evaluated|2.353|10.521|0.465|1.76|24.17|1.04|21.14|2.18|
|145|HyperLLM prompt dense LR 0.004|0|evaluated|2.338|10.358|0.467|1.58|13.38|0.41|23.80|2.17|
|146|Direct Transformer · repeat of 02|0|evaluated|2.926|18.646|0.363|0.77|8.00|0.15|17.78|1.75|
|147|HyperLLM prompt LR 0.032|0|evaluated|2.469|11.810|0.440|1.02|17.91|0.36|34.08|2.14|
|148|Direct Transformer LR 0.032|0|evaluated|2.366|10.659|0.460|0.99|13.42|0.15|52.17|1.75|
|149|Direct · matched LR 0.032|0|evaluated|2.377|10.768|0.457|0.95|15.10|0.15|47.89|1.75|
|150|HyperLLM prompt LR 0.032|1|evaluated|2.478|11.913|0.439|0.98|20.27|0.36|28.89|2.15|
|151|Direct Transformer LR 0.032|1|evaluated|2.359|10.583|0.460|0.87|10.07|0.15|38.48|1.75|
|152|Direct · matched LR 0.032|1|evaluated|2.373|10.726|0.460|0.94|17.14|0.15|33.14|1.75|
|153|HyperLLM prompt LR 0.032|2|evaluated|2.471|11.833|0.440|0.98|24.20|0.36|28.62|2.15|
|154|Direct Transformer LR 0.032|2|evaluated|2.371|10.704|0.458|0.77|9.79|0.15|25.95|1.75|
|155|Direct · matched LR 0.032|2|evaluated|2.384|10.850|0.456|0.76|9.62|0.15|22.77|1.75|
|156|HyperLLM static LR 0.032|0|evaluated|2.466|11.771|0.441|0.87|7.48|0.15|28.44|1.92|
|157|HyperHyperLLM prompt dense LR 0.008|0|evaluated|2.345|10.429|0.465|1.77|26.09|1.04|20.44|2.18|
|158|HyperLLM prompt dense LR 0.008|0|evaluated|2.328|10.262|0.467|1.73|15.52|0.41|34.60|2.17|
|159|HyperLLM prompt LR 0.064|0|not needed|—|—|—|—|—|—|—|—|
|160|Direct Transformer LR 0.064|0|evaluated|2.843|17.162|0.358|0.77|7.38|0.15|17.67|1.75|
|161|Direct · matched LR 0.064|0|not needed|—|—|—|—|—|—|—|—|
|162|HyperLLM prompt LR 0.064|1|not needed|—|—|—|—|—|—|—|—|
|163|Direct Transformer LR 0.064|1|evaluated|3.029|20.679|0.318|0.79|7.44|0.15|22.70|1.75|
|164|Direct · matched LR 0.064|1|not needed|—|—|—|—|—|—|—|—|
|165|HyperLLM prompt LR 0.064|2|not needed|—|—|—|—|—|—|—|—|
|166|Direct Transformer LR 0.064|2|evaluated|3.018|20.460|0.326|0.79|7.28|0.15|22.46|1.75|
|167|Direct · matched LR 0.064|2|not needed|—|—|—|—|—|—|—|—|
|168|HyperLLM static LR 0.064|0|not needed|—|—|—|—|—|—|—|—|
|169|HyperHyperLLM prompt dense LR 0.016|0|evaluated|2.403|11.054|0.451|1.83|20.46|1.04|11.84|2.18|
|170|HyperLLM prompt dense LR 0.016|0|evaluated|2.399|11.016|0.454|1.70|11.40|0.41|21.13|2.17|

- [01 · HyperHyperLLM prompt](01/experiment.md) — Small development panel NLL from 7.420 to 3.071. Inspect held-out comparisons before interpreting this trajectory.
- [02 · Direct Transformer](02/experiment.md) — Small development panel NLL from 7.496 to 2.933. Inspect held-out comparisons before interpreting this trajectory.
- [03 · Direct · matched](03/experiment.md) — Small development panel NLL from 7.420 to 2.919. Inspect held-out comparisons before interpreting this trajectory.
- [04 · HyperLLM prompt](04/experiment.md) — Small development panel NLL from 7.420 to 3.067. Inspect held-out comparisons before interpreting this trajectory.
- [05 · HyperHyperLLM prompt](05/experiment.md) — Small development panel NLL from 7.508 to 3.018. Inspect held-out comparisons before interpreting this trajectory.
- [06 · Direct Transformer](06/experiment.md) — Small development panel NLL from 7.503 to 2.919. Inspect held-out comparisons before interpreting this trajectory.
- [07 · Direct · matched](07/experiment.md) — Small development panel NLL from 7.508 to 2.853. Inspect held-out comparisons before interpreting this trajectory.
- [08 · HyperLLM prompt](08/experiment.md) — Small development panel NLL from 7.508 to 2.956. Inspect held-out comparisons before interpreting this trajectory.
- [09 · HyperHyperLLM prompt](09/experiment.md) — Small development panel NLL from 7.403 to 3.072. Inspect held-out comparisons before interpreting this trajectory.
- [10 · Direct Transformer](10/experiment.md) — Small development panel NLL from 7.286 to 2.894. Inspect held-out comparisons before interpreting this trajectory.
- [11 · Direct · matched](11/experiment.md) — Small development panel NLL from 7.403 to 2.901. Inspect held-out comparisons before interpreting this trajectory.
- [12 · HyperLLM prompt](12/experiment.md) — Small development panel NLL from 7.403 to 3.013. Inspect held-out comparisons before interpreting this trajectory.
- [13 · HyperHyperLLM prompt LR 0.0005](13/experiment.md) — Small development panel NLL from 7.420 to 3.425. Inspect held-out comparisons before interpreting this trajectory.
- [14 · HyperHyperLLM prompt LR 0.002](14/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [15 · HN ← 02](15/experiment.md) — Regression objective from first logged 1.884810 to 0.000020. Weight error alone cannot establish functional preservation.
- [16 · HN ← 06](16/experiment.md) — Regression objective from first logged 1.841378 to 0.004525. Weight error alone cannot establish functional preservation.
- [17 · HN ← 10](17/experiment.md) — Regression objective from first logged 1.844569 to 0.004330. Weight error alone cannot establish functional preservation.
- [18 · HHN ← 15,16,17](18/experiment.md) — Regression objective from first logged 1.553827 to 0.002437. Weight error alone cannot establish functional preservation.
- [19 · HN ← 02 mse](19/experiment.md) — Regression objective from first logged 0.030288 to 0.000000. Weight error alone cannot establish functional preservation.
- [20 · HN ← 06 mse](20/experiment.md) — Regression objective from first logged 0.029503 to 0.000063. Weight error alone cannot establish functional preservation.
- [21 · HN ← 10 mse](21/experiment.md) — Regression objective from first logged 0.029591 to 0.000061. Weight error alone cannot establish functional preservation.
- [22 · HHN ← 19,20,21](22/experiment.md) — Regression objective from first logged 1.595475 to 0.002127. Weight error alone cannot establish functional preservation.
- [23 · HHN ← 15,16,17 mse](23/experiment.md) — Regression objective from first logged 0.044769 to 0.000071. Weight error alone cannot establish functional preservation.
- [24 · HN ← 02 cosine](24/experiment.md) — Regression objective from first logged 1.978031 to 0.000019. Weight error alone cannot establish functional preservation.
- [25 · HN ← 06 cosine](25/experiment.md) — Regression objective from first logged 1.932144 to 0.004494. Weight error alone cannot establish functional preservation.
- [26 · HN ← 10 cosine](26/experiment.md) — Regression objective from first logged 1.935547 to 0.004444. Weight error alone cannot establish functional preservation.
- [27 · HHN ← 24,25,26](27/experiment.md) — Regression objective from first logged 1.564013 to 0.002672. Weight error alone cannot establish functional preservation.
- [28 · HHN ← 15,16,17 cosine](28/experiment.md) — Regression objective from first logged 1.653985 to 0.002404. Weight error alone cannot establish functional preservation.
- [29 · HN ← 02 width 128](29/experiment.md) — Regression objective from first logged 1.752928 to 0.000006. Weight error alone cannot establish functional preservation.
- [30 · HN ← 06 width 128](30/experiment.md) — Regression objective from first logged 1.859940 to 0.001675. Weight error alone cannot establish functional preservation.
- [31 · HN ← 10 width 128](31/experiment.md) — Regression objective from first logged 1.864019 to 0.001635. Weight error alone cannot establish functional preservation.
- [32 · HHN ← 29,30,31](32/experiment.md) — Regression objective from first logged 1.500391 to 0.002719. Weight error alone cannot establish functional preservation.
- [33 · HHN ← 15,16,17 width 128](33/experiment.md) — Regression objective from first logged 1.574536 to 0.001564. Weight error alone cannot establish functional preservation.
- [34 · HN ← 02 chunk 64](34/experiment.md) — Regression objective from first logged 1.841771 to 0.245102. Weight error alone cannot establish functional preservation.
- [35 · HN ← 06 chunk 64](35/experiment.md) — Regression objective from first logged 1.849288 to 0.246261. Weight error alone cannot establish functional preservation.
- [36 · HN ← 10 chunk 64](36/experiment.md) — Regression objective from first logged 1.847138 to 0.248505. Weight error alone cannot establish functional preservation.
- [37 · HHN ← 34,35,36](37/experiment.md) — Regression objective from first logged 1.362639 to 0.003182. Weight error alone cannot establish functional preservation.
- [38 · HHN ← 15,16,17 chunk 64](38/experiment.md) — Regression objective from first logged 1.553000 to 0.254750. Weight error alone cannot establish functional preservation.
- [39 · HHN ← 15](39/experiment.md) — Regression objective from first logged 1.905148 to 0.000095. Weight error alone cannot establish functional preservation.
- [40 · HHN ← 16](40/experiment.md) — Regression objective from first logged 1.445621 to 0.001561. Weight error alone cannot establish functional preservation.
- [41 · HHN ← 17](41/experiment.md) — Regression objective from first logged 1.458903 to 0.001298. Weight error alone cannot establish functional preservation.
- [42 · HHN ← 15,16](42/experiment.md) — Regression objective from first logged 1.618855 to 0.000640. Weight error alone cannot establish functional preservation.
- [43 · HHN ← 15,17](43/experiment.md) — Regression objective from first logged 1.623591 to 0.000829. Weight error alone cannot establish functional preservation.
- [44 · HHN ← 16,17](44/experiment.md) — Regression objective from first logged 1.460661 to 0.003557. Weight error alone cannot establish functional preservation.
- [45 · HHN ← 15,16,17 early](45/experiment.md) — Regression objective from first logged 1.657142 to 0.002060. Weight error alone cannot establish functional preservation.
- [46 · HN ← 02](46/experiment.md) — Regression objective from first logged 1.830517 to 0.004038. Weight error alone cannot establish functional preservation.
- [47 · HN ← 06](47/experiment.md) — Regression objective from first logged 1.836551 to 0.004697. Weight error alone cannot establish functional preservation.
- [48 · HN ← 10](48/experiment.md) — Regression objective from first logged 1.842348 to 0.004343. Weight error alone cannot establish functional preservation.
- [49 · HHN ← 46,47,48](49/experiment.md) — Regression objective from first logged 1.454601 to 0.002416. Weight error alone cannot establish functional preservation.
- [50 · HHN ← 15,16,17](50/experiment.md) — Regression objective from first logged 1.554480 to 0.004446. Weight error alone cannot establish functional preservation.
- [51 · HHN ← 15,16,17](51/experiment.md) — Regression objective from first logged 1.552048 to 0.005075. Weight error alone cannot establish functional preservation.
- [52 · HyperHyperLLM static](52/experiment.md) — Small development panel NLL from 7.420 to 3.074. Inspect held-out comparisons before interpreting this trajectory.
- [53 · HyperLLM static](53/experiment.md) — Small development panel NLL from 7.420 to 3.041. Inspect held-out comparisons before interpreting this trajectory.
- [54 · HyperHyperLLM static](54/experiment.md) — Small development panel NLL from 7.508 to 3.019. Inspect held-out comparisons before interpreting this trajectory.
- [55 · HyperLLM static](55/experiment.md) — Small development panel NLL from 7.508 to 2.944. Inspect held-out comparisons before interpreting this trajectory.
- [56 · HyperHyperLLM static](56/experiment.md) — Small development panel NLL from 7.403 to 3.079. Inspect held-out comparisons before interpreting this trajectory.
- [57 · HyperLLM static](57/experiment.md) — Small development panel NLL from 7.403 to 2.987. Inspect held-out comparisons before interpreting this trajectory.
- [58 · HyperHyperLLM static LR 0.0005](58/experiment.md) — Small development panel NLL from 7.420 to 3.414. Inspect held-out comparisons before interpreting this trajectory.
- [59 · HyperHyperLLM static LR 0.002](59/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [60 · HyperHyperLLM token](60/experiment.md) — Small development panel NLL from 7.420 to 3.023. Inspect held-out comparisons before interpreting this trajectory.
- [61 · HyperLLM token](61/experiment.md) — Small development panel NLL from 7.420 to 2.953. Inspect held-out comparisons before interpreting this trajectory.
- [62 · HyperHyperLLM token](62/experiment.md) — Small development panel NLL from 7.508 to 2.941. Inspect held-out comparisons before interpreting this trajectory.
- [63 · HyperLLM token](63/experiment.md) — Small development panel NLL from 7.508 to 2.911. Inspect held-out comparisons before interpreting this trajectory.
- [64 · HyperHyperLLM token](64/experiment.md) — Small development panel NLL from 7.403 to 2.976. Inspect held-out comparisons before interpreting this trajectory.
- [65 · HyperLLM token](65/experiment.md) — Small development panel NLL from 7.403 to 2.959. Inspect held-out comparisons before interpreting this trajectory.
- [66 · HyperHyperLLM token LR 0.0005](66/experiment.md) — Small development panel NLL from 7.420 to 3.357. Inspect held-out comparisons before interpreting this trajectory.
- [67 · HyperHyperLLM token LR 0.002](67/experiment.md) — Small development panel NLL from 7.420 to 2.771. Inspect held-out comparisons before interpreting this trajectory.
- [68 · HyperHyperLLM prompt dense](68/experiment.md) — Small development panel NLL from 7.439 to 2.411. Inspect held-out comparisons before interpreting this trajectory.
- [69 · HyperLLM prompt dense](69/experiment.md) — Small development panel NLL from 7.409 to 2.406. Inspect held-out comparisons before interpreting this trajectory.
- [70 · HyperHyperLLM prompt dense](70/experiment.md) — Small development panel NLL from 7.442 to 2.443. Inspect held-out comparisons before interpreting this trajectory.
- [71 · HyperLLM prompt dense](71/experiment.md) — Small development panel NLL from 7.428 to 2.384. Inspect held-out comparisons before interpreting this trajectory.
- [72 · HyperHyperLLM prompt dense](72/experiment.md) — Small development panel NLL from 7.429 to 2.434. Inspect held-out comparisons before interpreting this trajectory.
- [73 · HyperLLM prompt dense](73/experiment.md) — Small development panel NLL from 7.391 to 2.393. Inspect held-out comparisons before interpreting this trajectory.
- [74 · HN ← 02 code seed 1](74/experiment.md) — Regression objective from first logged 1.838480 to 0.004182. Weight error alone cannot establish functional preservation.
- [75 · HN ← 06 code seed 1](75/experiment.md) — Regression objective from first logged 1.897858 to 0.000014. Weight error alone cannot establish functional preservation.
- [76 · HN ← 10 code seed 1](76/experiment.md) — Regression objective from first logged 1.845989 to 0.004726. Weight error alone cannot establish functional preservation.
- [77 · HN ← 02 code seed 2](77/experiment.md) — Regression objective from first logged 1.832005 to 0.004560. Weight error alone cannot establish functional preservation.
- [78 · HN ← 06 code seed 2](78/experiment.md) — Regression objective from first logged 1.839325 to 0.004520. Weight error alone cannot establish functional preservation.
- [79 · HN ← 10 code seed 2](79/experiment.md) — Regression objective from first logged 1.889667 to 0.000270. Weight error alone cannot establish functional preservation.
- [80 · HHN ← 15,16,17 code roll +1](80/experiment.md) — Regression objective from first logged 1.553496 to 0.004470. Weight error alone cannot establish functional preservation.
- [81 · HHN ← 15,16,17 code roll +2](81/experiment.md) — Regression objective from first logged 1.551955 to 0.004667. Weight error alone cannot establish functional preservation.
- [L01 · HyperHyperLLM prompt large](L01/experiment.md) — Small development panel NLL from 7.505 to 2.499. Inspect held-out comparisons before interpreting this trajectory.
- [82 · HyperHyperLLM prompt LR 0.002 · repeat of 14](82/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [83 · HyperLLM prompt LR 0.002](83/experiment.md) — Small development panel NLL from 7.420 to 2.707. Inspect held-out comparisons before interpreting this trajectory.
- [84 · Direct Transformer LR 0.002](84/experiment.md) — Small development panel NLL from 7.496 to 2.662. Inspect held-out comparisons before interpreting this trajectory.
- [85 · Direct · matched LR 0.002](85/experiment.md) — Small development panel NLL from 7.420 to 2.661. Inspect held-out comparisons before interpreting this trajectory.
- [86 · HyperHyperLLM prompt LR 0.002](86/experiment.md) — Small development panel NLL from 7.508 to 2.744. Inspect held-out comparisons before interpreting this trajectory.
- [87 · HyperLLM prompt LR 0.002](87/experiment.md) — Small development panel NLL from 7.508 to 2.663. Inspect held-out comparisons before interpreting this trajectory.
- [88 · Direct Transformer LR 0.002](88/experiment.md) — Small development panel NLL from 7.503 to 2.653. Inspect held-out comparisons before interpreting this trajectory.
- [89 · Direct · matched LR 0.002](89/experiment.md) — Small development panel NLL from 7.508 to 2.636. Inspect held-out comparisons before interpreting this trajectory.
- [90 · HyperHyperLLM prompt LR 0.002](90/experiment.md) — Small development panel NLL from 7.403 to 2.758. Inspect held-out comparisons before interpreting this trajectory.
- [91 · HyperLLM prompt LR 0.002](91/experiment.md) — Small development panel NLL from 7.403 to 2.716. Inspect held-out comparisons before interpreting this trajectory.
- [92 · Direct Transformer LR 0.002](92/experiment.md) — Small development panel NLL from 7.286 to 2.650. Inspect held-out comparisons before interpreting this trajectory.
- [93 · Direct · matched LR 0.002](93/experiment.md) — Small development panel NLL from 7.403 to 2.619. Inspect held-out comparisons before interpreting this trajectory.
- [94 · HyperHyperLLM prompt LR 0.004](94/experiment.md) — Small development panel NLL from 7.420 to 2.511. Inspect held-out comparisons before interpreting this trajectory.
- [95 · HyperLLM prompt LR 0.004](95/experiment.md) — Small development panel NLL from 7.420 to 2.441. Inspect held-out comparisons before interpreting this trajectory.
- [96 · Direct Transformer LR 0.004](96/experiment.md) — Small development panel NLL from 7.496 to 2.459. Inspect held-out comparisons before interpreting this trajectory.
- [97 · Direct · matched LR 0.004](97/experiment.md) — Small development panel NLL from 7.420 to 2.461. Inspect held-out comparisons before interpreting this trajectory.
- [98 · HyperHyperLLM prompt LR 0.004](98/experiment.md) — Small development panel NLL from 7.508 to 2.532. Inspect held-out comparisons before interpreting this trajectory.
- [99 · HyperLLM prompt LR 0.004](99/experiment.md) — Small development panel NLL from 7.508 to 2.495. Inspect held-out comparisons before interpreting this trajectory.
- [100 · Direct Transformer LR 0.004](100/experiment.md) — Small development panel NLL from 7.503 to 2.432. Inspect held-out comparisons before interpreting this trajectory.
- [101 · Direct · matched LR 0.004](101/experiment.md) — Small development panel NLL from 7.508 to 2.461. Inspect held-out comparisons before interpreting this trajectory.
- [102 · HyperHyperLLM prompt LR 0.004](102/experiment.md) — Small development panel NLL from 7.403 to 2.533. Inspect held-out comparisons before interpreting this trajectory.
- [103 · HyperLLM prompt LR 0.004](103/experiment.md) — Small development panel NLL from 7.403 to 2.475. Inspect held-out comparisons before interpreting this trajectory.
- [104 · Direct Transformer LR 0.004](104/experiment.md) — Small development panel NLL from 7.286 to 2.443. Inspect held-out comparisons before interpreting this trajectory.
- [105 · Direct · matched LR 0.004](105/experiment.md) — Small development panel NLL from 7.403 to 2.441. Inspect held-out comparisons before interpreting this trajectory.
- [106 · HyperHyperLLM prompt LR 0.008](106/experiment.md) — Small development panel NLL from 7.420 to 2.465. Inspect held-out comparisons before interpreting this trajectory.
- [107 · HyperLLM prompt LR 0.008](107/experiment.md) — Small development panel NLL from 7.420 to 2.367. Inspect held-out comparisons before interpreting this trajectory.
- [108 · Direct Transformer LR 0.008](108/experiment.md) — Small development panel NLL from 7.496 to 2.357. Inspect held-out comparisons before interpreting this trajectory.
- [109 · Direct · matched LR 0.008](109/experiment.md) — Small development panel NLL from 7.420 to 2.369. Inspect held-out comparisons before interpreting this trajectory.
- [110 · HyperHyperLLM prompt LR 0.008](110/experiment.md) — Small development panel NLL from 7.508 to 2.454. Inspect held-out comparisons before interpreting this trajectory.
- [111 · HyperLLM prompt LR 0.008](111/experiment.md) — Small development panel NLL from 7.508 to 2.387. Inspect held-out comparisons before interpreting this trajectory.
- [112 · Direct Transformer LR 0.008](112/experiment.md) — Small development panel NLL from 7.503 to 2.358. Inspect held-out comparisons before interpreting this trajectory.
- [113 · Direct · matched LR 0.008](113/experiment.md) — Small development panel NLL from 7.508 to 2.374. Inspect held-out comparisons before interpreting this trajectory.
- [114 · HyperHyperLLM prompt LR 0.008](114/experiment.md) — Small development panel NLL from 7.403 to 2.419. Inspect held-out comparisons before interpreting this trajectory.
- [115 · HyperLLM prompt LR 0.008](115/experiment.md) — Small development panel NLL from 7.403 to 2.358. Inspect held-out comparisons before interpreting this trajectory.
- [116 · Direct Transformer LR 0.008](116/experiment.md) — Small development panel NLL from 7.286 to 2.362. Inspect held-out comparisons before interpreting this trajectory.
- [117 · Direct · matched LR 0.008](117/experiment.md) — Small development panel NLL from 7.403 to 2.350. Inspect held-out comparisons before interpreting this trajectory.
- [118 · HyperHyperLLM prompt LR 0.016](118/experiment.md) — Small development panel NLL from 7.420 to 2.511. Inspect held-out comparisons before interpreting this trajectory.
- [119 · HyperLLM prompt LR 0.016](119/experiment.md) — Small development panel NLL from 7.420 to 2.360. Inspect held-out comparisons before interpreting this trajectory.
- [120 · Direct Transformer LR 0.016](120/experiment.md) — Small development panel NLL from 7.496 to 2.333. Inspect held-out comparisons before interpreting this trajectory.
- [121 · Direct · matched LR 0.016](121/experiment.md) — Small development panel NLL from 7.420 to 2.338. Inspect held-out comparisons before interpreting this trajectory.
- [122 · HyperHyperLLM prompt LR 0.016](122/experiment.md) — Small development panel NLL from 7.508 to 2.493. Inspect held-out comparisons before interpreting this trajectory.
- [123 · HyperLLM prompt LR 0.016](123/experiment.md) — Small development panel NLL from 7.508 to 2.359. Inspect held-out comparisons before interpreting this trajectory.
- [124 · Direct Transformer LR 0.016](124/experiment.md) — Small development panel NLL from 7.503 to 2.296. Inspect held-out comparisons before interpreting this trajectory.
- [125 · Direct · matched LR 0.016](125/experiment.md) — Small development panel NLL from 7.508 to 2.341. Inspect held-out comparisons before interpreting this trajectory.
- [126 · HyperHyperLLM prompt LR 0.016](126/experiment.md) — Small development panel NLL from 7.403 to 2.520. Inspect held-out comparisons before interpreting this trajectory.
- [127 · HyperLLM prompt LR 0.016](127/experiment.md) — Small development panel NLL from 7.403 to 2.355. Inspect held-out comparisons before interpreting this trajectory.
- [128 · Direct Transformer LR 0.016](128/experiment.md) — Small development panel NLL from 7.286 to 2.339. Inspect held-out comparisons before interpreting this trajectory.
- [129 · Direct · matched LR 0.016](129/experiment.md) — Small development panel NLL from 7.403 to 2.342. Inspect held-out comparisons before interpreting this trajectory.
- [130 · HyperHyperLLM static LR 0.002](130/experiment.md) — Small development panel NLL from 7.420 to 2.742. Inspect held-out comparisons before interpreting this trajectory.
- [131 · HyperLLM static LR 0.002](131/experiment.md) — Small development panel NLL from 7.420 to 2.700. Inspect held-out comparisons before interpreting this trajectory.
- [132 · HyperHyperLLM static LR 0.004](132/experiment.md) — Small development panel NLL from 7.420 to 2.507. Inspect held-out comparisons before interpreting this trajectory.
- [133 · HyperLLM static LR 0.004](133/experiment.md) — Small development panel NLL from 7.420 to 2.440. Inspect held-out comparisons before interpreting this trajectory.
- [134 · HyperHyperLLM static LR 0.008](134/experiment.md) — Small development panel NLL from 7.420 to 2.446. Inspect held-out comparisons before interpreting this trajectory.
- [135 · HyperLLM static LR 0.008](135/experiment.md) — Small development panel NLL from 7.420 to 2.359. Inspect held-out comparisons before interpreting this trajectory.
- [136 · HyperHyperLLM static LR 0.016](136/experiment.md) — Small development panel NLL from 7.420 to 2.540. Inspect held-out comparisons before interpreting this trajectory.
- [137 · HyperLLM static LR 0.016](137/experiment.md) — Small development panel NLL from 7.420 to 2.355. Inspect held-out comparisons before interpreting this trajectory.
- [138 · HyperHyperLLM prompt dense LR 0.00025](138/experiment.md) — Small development panel NLL from 7.439 to 2.884. Inspect held-out comparisons before interpreting this trajectory.
- [139 · HyperLLM prompt dense LR 0.00025](139/experiment.md) — Small development panel NLL from 7.409 to 2.851. Inspect held-out comparisons before interpreting this trajectory.
- [140 · HyperHyperLLM prompt dense LR 0.0005](140/experiment.md) — Small development panel NLL from 7.439 to 2.562. Inspect held-out comparisons before interpreting this trajectory.
- [141 · HyperLLM prompt dense LR 0.0005](141/experiment.md) — Small development panel NLL from 7.409 to 2.550. Inspect held-out comparisons before interpreting this trajectory.
- [142 · HyperHyperLLM prompt dense LR 0.002](142/experiment.md) — Small development panel NLL from 7.439 to 2.319. Inspect held-out comparisons before interpreting this trajectory.
- [143 · HyperLLM prompt dense LR 0.002](143/experiment.md) — Small development panel NLL from 7.409 to 2.365. Inspect held-out comparisons before interpreting this trajectory.
- [144 · HyperHyperLLM prompt dense LR 0.004](144/experiment.md) — Small development panel NLL from 7.439 to 2.319. Inspect held-out comparisons before interpreting this trajectory.
- [145 · HyperLLM prompt dense LR 0.004](145/experiment.md) — Small development panel NLL from 7.409 to 2.312. Inspect held-out comparisons before interpreting this trajectory.
- [146 · Direct Transformer · repeat of 02](146/experiment.md) — Small development panel NLL from 7.496 to 2.933. Inspect held-out comparisons before interpreting this trajectory.
- [147 · HyperLLM prompt LR 0.032](147/experiment.md) — Small development panel NLL from 7.420 to 2.448. Inspect held-out comparisons before interpreting this trajectory.
- [148 · Direct Transformer LR 0.032](148/experiment.md) — Small development panel NLL from 7.496 to 2.321. Inspect held-out comparisons before interpreting this trajectory.
- [149 · Direct · matched LR 0.032](149/experiment.md) — Small development panel NLL from 7.420 to 2.341. Inspect held-out comparisons before interpreting this trajectory.
- [150 · HyperLLM prompt LR 0.032](150/experiment.md) — Small development panel NLL from 7.508 to 2.460. Inspect held-out comparisons before interpreting this trajectory.
- [151 · Direct Transformer LR 0.032](151/experiment.md) — Small development panel NLL from 7.503 to 2.316. Inspect held-out comparisons before interpreting this trajectory.
- [152 · Direct · matched LR 0.032](152/experiment.md) — Small development panel NLL from 7.508 to 2.325. Inspect held-out comparisons before interpreting this trajectory.
- [153 · HyperLLM prompt LR 0.032](153/experiment.md) — Small development panel NLL from 7.403 to 2.465. Inspect held-out comparisons before interpreting this trajectory.
- [154 · Direct Transformer LR 0.032](154/experiment.md) — Small development panel NLL from 7.286 to 2.337. Inspect held-out comparisons before interpreting this trajectory.
- [155 · Direct · matched LR 0.032](155/experiment.md) — Small development panel NLL from 7.403 to 2.337. Inspect held-out comparisons before interpreting this trajectory.
- [156 · HyperLLM static LR 0.032](156/experiment.md) — Small development panel NLL from 7.420 to 2.440. Inspect held-out comparisons before interpreting this trajectory.
- [157 · HyperHyperLLM prompt dense LR 0.008](157/experiment.md) — Small development panel NLL from 7.439 to 2.324. Inspect held-out comparisons before interpreting this trajectory.
- [158 · HyperLLM prompt dense LR 0.008](158/experiment.md) — Small development panel NLL from 7.409 to 2.288. Inspect held-out comparisons before interpreting this trajectory.
- [160 · Direct Transformer LR 0.064](160/experiment.md) — Small development panel NLL from 7.496 to 2.847. Inspect held-out comparisons before interpreting this trajectory.
- [163 · Direct Transformer LR 0.064](163/experiment.md) — Small development panel NLL from 7.503 to 3.034. Inspect held-out comparisons before interpreting this trajectory.
- [166 · Direct Transformer LR 0.064](166/experiment.md) — Small development panel NLL from 7.286 to 3.009. Inspect held-out comparisons before interpreting this trajectory.
- [169 · HyperHyperLLM prompt dense LR 0.016](169/experiment.md) — Small development panel NLL from 7.439 to 2.379. Inspect held-out comparisons before interpreting this trajectory.
- [170 · HyperLLM prompt dense LR 0.016](170/experiment.md) — Small development panel NLL from 7.409 to 2.376. Inspect held-out comparisons before interpreting this trajectory.
