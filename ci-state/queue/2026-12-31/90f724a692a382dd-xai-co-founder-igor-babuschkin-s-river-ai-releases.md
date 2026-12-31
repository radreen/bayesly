# REVIEW: xAI co-founder Igor Babuschkin's River AI releases River-1-Base, an open-weight model with 2.66T total and 52.8B active parameters and a 1M-token context window (River AI)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://river.ai/river-1-base
- Published: 2026-12-31T18:54:34+00:00
- Score: 1.07 {'reliability': 0.7, 'relevance': 0.4, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'names_bonus': 0.12, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](90f724a692a382dd-xai-co-founder-igor-babuschkin-s-river-ai-releases-01.png)
![slide 2](90f724a692a382dd-xai-co-founder-igor-babuschkin-s-river-ai-releases-02.png)
![slide 3](90f724a692a382dd-xai-co-founder-igor-babuschkin-s-river-ai-releases-03.png)
![slide 4](90f724a692a382dd-xai-co-founder-igor-babuschkin-s-river-ai-releases-04.png)
![slide 5](90f724a692a382dd-xai-co-founder-igor-babuschkin-s-river-ai-releases-05.png)
![slide 6](90f724a692a382dd-xai-co-founder-igor-babuschkin-s-river-ai-releases-06.png)
- Image warning: card.confidence_reason trimmed from 87 to 70 chars.

## Confidence: high — Detailed primary technical release covering team size, hardware, parameters, and costs.

## Threads
```
A team of 4 people built a 2.66-trillion parameter open-weight AI model in roughly 60 days.

River AI released River-1-Base with a 1M-token context window. It activates 52.8B parameters per token on NVIDIA GB300 GPUs. The company says the full training run cost around $7.5M. Complete weights are on Hugging Face under a permissive license.

Can 4-person teams outpace traditional AI labs on open models?
```

## X
```
A team of 4 built a 2.66T parameter AI model in roughly 60 days.

River AI released River-1-Base with a 1M context window. The team says training cost ~$7.5M on NVIDIA GB300 GPUs.

Will small teams outpace big labs on open models?
```

## Instagram
```
A 4-person team at River AI built a 2.66-trillion parameter open-weight model in roughly 60 days.

River-1-Base has a native 1M-token context window and activates 52.8B parameters per token. The team trained it on 2,304 NVIDIA GB300 GPUs, using 15.42 trillion tokens.

River AI claims the entire training run cost roughly $7.5M all-in. The open weights are out on Hugging Face under a permissive license requiring downstream models to retain "River" in their name.

Can small, lean teams outperform major labs in open AI development?

#ai #llm #opensource #tech #nvidia
```

**Opinion line:** 

## Facts used (check each against the source)
- A 4-person team at River built the entire project in roughly 60 days
- 2.66-trillion-parameter open-weight foundation model that activates 52.8B parameters per token
- native 1M-token context
- entire run consumed roughly 1.38M GB300 GPU-hours, or ~$7.5M all-in
- 2,304 NVIDIA GB300 GPUs
- releasing the complete open weights of River-1-Base on Hugging Face

**Editor notes:** 

## Source text (as collected from the feed)

Today we are releasing River-1-Base , a 2.66-trillion-parameter open-weight foundation model that activates 52.8B parameters per token (50× sparsity) with a native 1M-token context . Built end-to-end by a team of 4 in ~60 days on NVIDIA GB300 GPUs at unprecedented training efficiency (57% MFU) , River-1-Base outperforms base and post-trained models built with 2× to 10× more pretraining compute.
Developed in the United States, River-1-Base advances two core goals at River:
Making frontier open-weight models practical comes down to two numbers that multiply together during pretraining:
Dense and moderately sparse models usually need 30+ trillion tokens to reach frontier coding and reasoning quality. Scaling total parameter capacity up while keeping active compute fixed lets the model learn much faster per token.
Public open-weight MoEs sit between 10× and 35× sparsity. Pushing sparsity higher shrinks per-expert matrix multiplies and increases all-to-all dispatch traffic, which normally drags GPU utilization down to 20%–35% MFU.
With River-1-Base , we set out to maximize both efficiencies at once. Every transformer layer routes across 1,536 fine-grained experts with only 16 active per token , paired with Engram conditional memory , reaching 2.66T total parameters at 52.8B active per token (50.4× sparsity) , the highest sparsity of any public autoregressive foundation model.
Even at 50× sparsity, our Rust and CUDA pretraining stack sustained 57% MFU and 97.7% rolling 24-hour goodput across 2,304 NVIDIA GB300 GPUs , more than double the MFU of prior open MoE runs on Blackwell racks. Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×–13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested.
Extreme cost efficiency. Combining 50× sample efficiency with 57% MFU and high goodput makes frontier pretraining dramatically more affordable: the entire run consumed roughly 1.38M GB300 GPU-hours , or ~$7.5M all-in at an example $5.45/hr market rate ( ~$6M at steady-state speed). Cost efficiency is paramount for us because we want River AI to be a profitable company that can power the broad diffusion of user-owned AI models.
A 4-person team at River built the entire project in roughly 60 days : running dozens of architecture ablations, writing our Rust and CUDA training engine and collective library from scratch, calibrating zero-shot μP scaling rules, curating the training curriculum, and executing the full GB300 run.
Primary-source specifications from released config.json files and technical reports.
We are releasing the complete open weights of River-1-Base on Hugging Face under a permissive license requiring only that downstream models keep “River” in their name. Teams ready to specialize open weights on their own data, tools, and domain rewards can collaborate with us on post-training using the River API .
River-1-Base separates model capacity from per-token compute and KV-cache size. All 62 layers use the same sparse Latent MoE block over a 4-stream residual highway, pairing a 3:1 mix of local and global attention with 235B parameters of Engram conditional memory .
Verified tensor dimensions and parameter accounting across the 4.96 TiB ( 254 -shard) checkpoint export.
All 62 layers use the same sparse Latent MoE block with zero dense layers, keeping the architecture uniform from input to output. The router reads the full 8,192 -dim state to pick the top 16 of 1,536 SwiGLU experts , while a separate projection compresses the token into a 4,096 -dim latent space for expert execution before projecting back and adding two shared experts. Running experts in half-width latent space cuts NVLink dispatch traffic in half.
Auxiliary load-balancing losses degrade language-modeling quality when expert counts pass a thousand. River-1-Base trains with zero auxiliary loss , updating expert selection biases after each step from a global FP32 load histogram while keeping Layer 0’s router in full FP32 to prevent BF16 tie-breaking skew.
River-1-Base alternates three local sliding-window GQA layers ( W = 2,048 ) with one global full-context layer every fourth block plus the final layer (16 global layers total). Local layers bound long-context compute and KV memory, while global layers carry full trajectory state.
Every global layer uses Projected Multi-Head Latent Attention (MLA) [1] over a shared 512 -dim latent vector. In FP8 serving, each global layer caches just 576 bytes per token ( 512 B latent + 64 B FP16 norm scales), a 14.2× reduction vs. 32-KV-head FP8 or 16-KV-head BF16 GQA. To reach 1M tokens without YaRN frequency warping, global layers drop rotary embeddings ( NoPE ) and scale query logits smoothly with length via Clipped Scalable Softmax (SSMax) :
s(p) = max(1, ((1 + (p + 1) / 2048) / 3) 0.1 ) , staying at 1.0 through 4,096 tokens and scaling smoothly across 262K and 1M contexts.
Every attention layer also applies Exclusive Self-Attention (XSA) to project out each head’s own value vector so heads focus on cross-token retrieval rather than copying the current token, paired with gated norms and short causal convolutions.
Single-stream residuals force deep MoE layers to overwrite shared features, while unconstrained multi-stream connections can diverge at scale. River-1-Base maintains 4 parallel residual streams stabilized by Doubly-Stochastic Hyper-Connections (DS-mHC) [2] , using 20 Sinkhorn-Knopp steps in FP32 to keep stream-mixing weights norm-preserving across depth.
To improve lexical and API recall without adding active FLOPs, Layers 1 and 30 prepend Engram conditional memory [3] : two lookup tables totaling 235B parameters , indexed by hashed canonical 2-, 3-, and 4-grams and gated against the layer’s hidden state. Engram tables sit in Grace host memory and stream over NVLink-C2C with negligible compute overhead.
At 2.66 trillion parameters, there is no budget for full-scale hyperparameter sweeps. Every learning rate, norm radius, and schedule rule was tuned on small proxies and transferred zero-shot to full scale.
Pairing constant-radius Frobenius sphere optimizers ( MuonH and AdamH ) [4] with μP [5] keeps hidden-layer step sizes width-invariant while bounding readout and router logits without softcaps. Across proxy sweeps from width 512 to 3,072 , the optimal learning rate stayed nearly flat (drift exponent −0.0035 ), transferring directly to width 8,192 .
Attention projections orthogonalize updates independently per head using 6-step Polar Express polynomials [6] instead of standard 5-step quintic iterations. Enabling it live during the run cut SwiGLU neuron dormancy rates by 40× to 70× and improved validation loss across nearly every domain.
Under sphere-constrained updates, quiet SwiGLU units gradually shrink toward zero norm, reaching 18.0% of FFN capacity early in the run. Across four checkpoint interventions, we split high-utilization neurons into dormant slots via exact function-preserving splits, reviving 269.6B parameters across the four waves and cutting final dormancy to 8.8% with zero loss jump.
River-1-Base trained on 14.05T tokens at 16K context (masking repeated boilerplate in git history while keeping it in context), extended to 262K across 1.19T long code, STEM, and book tokens, and finished with a 178B-token linear cooldown at native 1M context .
Training a 2.66T model with 1,536 experts per layer efficiently requires solving kernel launch overhead, collective contention, memory pressure, and frequent restarts. We co-designed our distributed training engine ( Cork ) and collective library ( RuCCL ) in Rust and CUDA specifically for NVIDIA GB300 NVL72 racks.
Sustained BF16-equivalent MFU (2.5 PFLOP/s dense peak per GB300) compared against published large-scale training runs and internal MoE baselines.
River-1-Base sustained 57.3% BF16-equivalent MFU (~ 4,000 tokens/GPU/s ) across 2,304 GB300 GPUs at 16K context and peaked at 57.7% document-masked MFU at 262K context. Steady-state training maintained 97.7% median rolling 24-hour goodput ( 99.7% peak , and 89.7% across all active stages including live kernel upgrades and neuron revivals).
Cork compiles the 62-layer forward, backward, optimizer, and collective schedule into a static per-GPU CUDA graph backed by a single pre-allocated memory arena, with zero Python in the training loop.
Standard NCCL collectives claim dozens of SMs and contend with concurrent matrix multiplies. RuCCL caps communication to 1–16 thread blocks, runs device-side All-to-All inside CUDA graphs with zero host sync, and pipelines reductions across NVLink and 4 RDMA rails per node, achieving 1.30× faster cross-rack AllReduce and 1.92× lower latency than NCCL 2.29.
A single persistent Blackwell MoE megakernel overlaps Tensor Core accumulation, peer returns, and fused SwiGLU quantization. Every step, dynamic replication lends hot experts’ trailing tokens to lighter GPUs in the same NVLink domain, cutting expert load skew from 1.38× to 1.08× .
Layers 0–50 execute dense and routed gate/up projections in per-row NVFP4 with stochastic rounding, transitioning to MXFP8 in layers 51–61 and down/gradient projections over FP32 master weights. Fused Activation Gradient Clipping runs in 51 ms/step (down from 1.55 s unfused), and Grace-Blackwell C2C host offload ran the 1M-context stage on 1,728 GPUs with zero recomputation.
A post-reduction gradient check caught two hardware BF16 bit-flips across 544,577 steps and verified clean numerics via automatic step replay. Every few steps, ranks also mirror an in-memory snapshot to a buddy rack: reloading 22.3 TB takes ~500 ms (vs. over 3 minutes from object storage), while async storage checkpoints cost under 300 ms per step.
Fair base-model evaluation requires ruling out pretraining leakage, including renamed files, vendored code, and older commits merged after a cutoff date. Our Private Eval Set (Dec 2026) comprises 2,000 newly authored open-source code files and arXiv papers published after every evaluated model’s cutoff, filtered against pre-December git history and n-gram overlap and scored in UTF-8 bits per byte (BPB).
UTF-8 bits per byte on post-cutoff open-source repositories and arXiv papers. Lower is better.
At 4K, River-1-Base had the lowest loss in all 12 programming languages in both comparisons. On arXiv, it led in all four disciplines against the released checkpoints and in three after recovery. Recovered Kimi narrowly led in mathematics (0.3758 vs. 0.3762 BPB). We also scored the same 43 multi-file code bundles, 28 large source files, and 60 long arXiv papers at 4K, 16K, and 64K maximum window sizes (with stride set to half the window). River-1-Base had the lowest aggregate BPB in each of the nine comparisons. Most of the gain came from 4K to 16K, as the longest input in the comparison was 41,095 River-1 tokens.
We report NLL / (ln 2 · utf8_bytes) in bits per byte. Lower is better. Negative Δ means River-1-Base leads.
The frontier line in the opening chart connects two runs from the same architecture lineage. Our earlier River-0-Base run ( 23.4B active, 6.5T tokens) already matched 33T-token DeepSeek-V4-Pro-Base across all four Private Eval Set splits and on SWE-bench Verified Func using 10.6× less compute . Scaling compute 5.4× to River-1-Base (still half of DeepSeek-V4-Pro-Base’s budget) drove large downstream gains: +16.0 pp on SWE-bench Verified Func, +20.4 pp on Aider Polyglot, +8.6 pp on GPQA Diamond, and +6.6 pp on MATH.
To test how lower pretraining loss translates into downstream problem solving before instruction tuning or RL, we evaluated River-1-Base head-to-head against DeepSeek-V4-Pro-Base (33T tokens) and River-0-Base (6.5T tokens) across coding, math, graduate science, and long-context comprehension (evaluated at 256K on LongBench-v2 to match DeepSeek-V4-Pro-Base).
Greedy decoding ( temperature = 0 ) under identical harnesses. Δ shows percentage-point gain over D
