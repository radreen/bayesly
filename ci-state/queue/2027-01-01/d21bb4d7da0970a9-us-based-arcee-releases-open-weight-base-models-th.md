# REVIEW: US-based Arcee releases open-weight base models, the 426B-parameter Neo-Flash, trained in ~19 days, and the 206B-parameter Neo-Lite, trained on 65T tokens (Arcee AI)

- Status: **pending_review** (nothing is published automatically)
- Source: Techmeme (press, reliability 0.7)
- Link: https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base
- Published: 2027-01-01T20:45:45+00:00
- Score: 1.02 {'reliability': 0.7, 'relevance': 0.6, 'novelty': 1.0, 'news_signal_bonus': 0.1, 'fresh_bonus': 0.18}
- Model: gemini-3.5-flash

## Images (carousel, in order)
![slide 1](d21bb4d7da0970a9-us-based-arcee-releases-open-weight-base-models-th-01.png)
![slide 2](d21bb4d7da0970a9-us-based-arcee-releases-open-weight-base-models-th-02.png)
![slide 3](d21bb4d7da0970a9-us-based-arcee-releases-open-weight-base-models-th-03.png)
![slide 4](d21bb4d7da0970a9-us-based-arcee-releases-open-weight-base-models-th-04.png)
![slide 5](d21bb4d7da0970a9-us-based-arcee-releases-open-weight-base-models-th-05.png)
![slide 6](d21bb4d7da0970a9-us-based-arcee-releases-open-weight-base-models-th-06.png)

## Confidence: high — Direct release post from Arcee AI detailing architecture and stats.

## Threads
```
Arcee just released Neo-Flash, a 426-billion parameter open-weight model trained in roughly 19 days.

To save compute, it re-runs its middle 24 layers three times per token, doubling effective depth from 48 to 96 layers. The company also dropped Neo-Lite, a 206B model trained on 65 trillion tokens. Arcee claims its new recipe matched its previous model's coding benchmark using 156x less compute.

Are compute-saving tricks like layer looping the future of open models?
```

## X
```
Arcee released a 426B open-weight model trained in just 19 days.

Neo-Flash re-uses middle layers to double depth from 48 to 96. A second 206B model was trained on 65 trillion tokens.

Will reusing layers beat simply adding more parameters?
```

## Instagram
```
Arcee just released Neo-Flash, a 426-billion parameter open-weight model trained in roughly 19 days on 18 trillion tokens.

Instead of building a deeper model from scratch, Neo-Flash passes data through its middle 24 layers three times per token. Arcee says this layer looping doubled its effective depth from 48 to 96 layers while keeping active parameters low.

The company also released Neo-Lite, a 206B model trained on 65 trillion tokens—which it calls the largest token budget reported for an open-weight model. Arcee claims its new training pipeline matched its previous model's code compression score using 156x less compute.

Do you prefer massive datasets or clever architecture tricks for open models?

#ai #openweight #machinelearning #llm #arcee
```

**Opinion line:** 

## Facts used (check each against the source)
- US-based Arcee releases open-weight base models, the 426B-parameter Neo-Flash, trained in ~19 days
- Neo-Lite-Base is a 206B-parameter model... trained for 65 trillion tokens, to our knowledge the largest publicly reported training token budget for an open-weight language model.
- By making three passes through the middle 24 layers of the model, we doubled the effective depth from 48 to 96 layers.
- our new pre-training recipe matches Trinity Large’s code loss on Uncheatable Eval using 156× less training compute.

**Editor notes:** All figures directly cited from Arcee AI's blog post.

## Source text (as collected from the feed)

To kick off the new year, we’re sharing our latest pre-training results and a look at how we’ve improved our training pipeline since we released the Trinity family. We’re releasing the first two members of Arcee’s second generation of pre-trained models, Neo-Flash-Base , the base model from our latest training run, and Neo-Lite-Base , an earlier model we trained for internal use.
Neo-Lite-Base is a 206B-parameter model with 4.07B active parameters per token trained for 65 trillion tokens, to our knowledge the largest publicly reported training token budget for an open-weight language model. Neo-Flash-Base is a looped transformer with 426B total parameters, 7.04B active parameters per single pass, and 13.19B weight activations per token when accounting for layer looping. The model was trained in approximately 19 days on 18 trillion tokens with layer looping enabled for the final 7.5 trillion tokens.
Building on the 64× expert sparsity of Trinity Large, Neo-Lite and Neo-Flash are extremely sparse with expert sparsity ratios of 128× and 144×, respectively. To maintain stable expert load balancing at these sparsities, we used our SMEBU technique for Neo-Lite and Aleph Alpha’s Exact Quantile Balancing (EQB) technique for Neo-Flash.
The biggest architectural difference between Lite and Flash is the introduction of layer looping. By making three passes through the middle 24 layers of the model, we doubled the effective depth from 48 to 96 layers. Across five model sizes in our scaling ladder, introducing looping for approximately the final 30% of pre-training improved performance across all four of our evaluation categories, with particularly strong gains in math and reasoning. We also show our new pre-training recipe delivers significant compute multipliers on coding capabilities, with Neo-Flash achieving Pareto frontier for the Uncheatable Eval code loss.
Arcee trained Neo Flash and Neo Lite to be natively long-context. Neo-Flash was pre-trained entirely at 64K context length, followed by 3T tokens of mid-training at 512K, enabled by our work in training efficiency discussed in subsequent sections. Additionally, global layers use NoPE (No Positional Encoding) and a biased Scalable-Softmax , with the same per-head query scaling used in Mistral Large 4 for better long context performance.
Long-context training also enabled Arcee to explicitly target agentic coding capabilities during pre-training. 40% of Neo-Flash’s pre-training tokens consisted of code, including repo-packed code augmented with pull requests or synthetic tasks such as writing a walkthrough or generating a set of questions and answers about the repository. High-quality synthetic data generation was a significant focus of our work on Neo and was instrumental in scaling our training dataset to 65T tokens.
In developing Lite and Flash, we integrated agentic tools into every part of our model development process, from improving training throughput and resolving cluster failures to optimizing inference for synthetic data generation and judging the outputs. These improvements, combined with the tooling we’ve developed, has given our small team a pre-training and mid-training pipeline that allows us to quickly customize and scale models with predictable outcomes.
Arcee continues to drive compute efficiency with our models, pushing Mixture-of-Experts sparsity aggressively among open models. Our previous model, Trinity Large, activated the top-4 out of 256 routed experts, and our new model, Neo Flash, pushes this to activating top-4 out of 576 routed experts. While being efficient to pre-train, this allows us to keep the effective active parameter count low even when introducing layer looping.
To measure our improvements on pre-training compared to our previous models, we look at both perplexity metrics as well as downstream evals to get a comprehensive view on our improvements.
We use the Code subset of Uncheatable Eval (October set) and plot the loss in bits-per-byte alongside many other open models. This lets us measure how well our models compress code. We didn’t optimize against this metric, making it a good measure to compare the improvement in our model recipe. For models that don’t disclose their training compute, we instead estimate the number of tokens and plot estimated pre-training compute. In addition to the Neo-Flash base model, we also evaluated the pre-train checkpoint (before any mid-training).
We also evaluated points in our scaling ladder, denoted by L-N where N indicates how many layers the model checkpoint has. This allows us to plot our compute efficiency over the recipe that produced Trinity Large. Based on the fitted scaling curve, our new pre-training recipe matches Trinity Large’s code loss on Uncheatable Eval using 156× less training compute.
To see how these improvements translate to downstream coding capabilities, we evaluated a collection of open-weight base models on the code subset of our pre-training evaluation suite (see appendix). Neo-Flash-Base outperforms Trinity Large by 5.16 points on this suite while using approximately 24% less training compute.
Neo Flash runs the middle half of its layers three times per token. We tested this change across five different scales on our scaling ladder before scaling it up for our final run, seeing strong gain in downstream evaluations, and a minor gain in training loss. First, we ran the smaller rungs of the scaling ladder with looping turned on from scratch, and we noticed that on our scaling ladder enabling layer looping didn’t affect the optimal learning rate. We then experimented with enabling layer looping midway through training.
Each experiment compared a pre-training run with layer looping enabled about 70% of the way through training to a checkpoint that continued without enabling layer looping. Initially, we experimented with naive looping - repeating the middle half of the layers, passing the residual from the end of the looping block back into the start of it. Though some papers present this setup as unstable, we found no such instability. Training loss increased briefly at the point of enabling looping, and then quickly recovered to its previous levels, quickly dropping below the loss of the non-looped run.
With this setup, we observed lower training loss at every rung on the scaling ladder, and we observed gains carry over to downstream evaluations. On our 69-task base-model suite, looping raises the overall score by 2.0 to 4.7 points across the five sizes (see appendix for details on the evaluation suite). All scores are between 0 and 100, with 100 corresponding to perfect performance. Every category improves at every size, with reasoning and math improving the most on the larger models. These checkpoints are also the same checkpoints used in the comparison against Trinity Large.
Additionally, branching off at the same point, we trained models with up to 9 repetitions of the middle half of the layers per forward pass. We saw more repetitions result in better downstream evaluations, with larger models appearing to gain more from additional repetitions. All the runs were stable during training, and we didn’t notice a gain in downstream evals or loss from an additional learning rate warmup during the introduction of the loops.
We also varied the point in the run at which we enabled looping. By plotting out the additional flops required for training, and the expected downstream evaluation gain over the non-looped model, we settled on enabling looping for Neo Flash, 70% of the way through training, for 3 repetitions.
When GLM-5.4 was announced, the launch blog mentioned their use of a write gate for the additional loops’ contributions to the residual stream. We experimented with multiple forms of the gating, and found that most forms of gating resulted in an increase in downstream evaluations. We found that the tokenwise formulation of the gate helped the most, and validated it at L16 for our scaling ladder.
We initialize the gate parameters to zero, so every token initially sees a gate output of 0.5. Since this initialization lowers the contribution of later loop passes to the residual stream, the jump in loss after the switch is much smaller than the jump observed with naive looping.
We also experimented with strategies for training models that support a variable number of loops at inference time. A model trained at a fixed number of passes does best at the number of passes it was trained at, and falls off sharply at other pass counts. However, one trained on a randomly sampled (sampled uniformly) number of passes can be evaluated at many different number of passes, and can even extrapolate beyond what it was trained within. We believe this approach holds potential, but the fixed loop checkpoints still outpaced the variable loop ones in downstream evaluations.
One of our goals with Neo-Lite was to see how far we could scale our training token budget without compromising the quality of our data mixture. Doing so allows us to further scale training at any model size, even to extreme training durations. By the end of training, Neo-Lite had seen 65 trillion tokens, nearly four times the number used to train Trinity Large.
We actively built our pre-training data pipeline while training Neo-Lite, meaning many of the datasets we developed were only available later in training. When putting together the Neo-Flash mix, we had the advantage of having all of these datasets available from the start. We used the same data proportions across the looping scaling ladder through to the final Neo-Flash pre-training run.
A key component of improving our data pipeline was scaling our synthetic data generation while maintaining the quality of the outputs. For web and STEM data, we developed a source-faithful rephrasing procedure in which the model first constructs a claim ledger documenting the statements made in the original text and their dependencies. This ledger is then used to generate multiple rephrasings of the document in a variety of styles, ranging from textbook explanations to courtroom cross-examinations. The model also audits its own generations for faithfulness to the original document as part of the same generation. Since the document and its rephrasings are already in the model’s KV cache, this provides a relatively inexpensive form of LLM-as-a-judge filtering.
Inspired by work on synthetic megadocs , we developed several strategies for combining the original source document with its synthetic variants to create long-context training data. By varying which generations are included and their ordering, we can create multiple distinct training examples from the same collection of synthetic generations. We also concatenated the rephrasing prompt, reasoning trace, and resulting generation to create reasoning demonstrations of the synthetic data generation process.
For code data, we started with multiple packings of high-quality repositories, varying the starting file and packing order. We then generated synthetic augmentations grounded in the original repository code, such as documentation, tutorials, question-and-answer sets, and proposed unit tests with explanations. We placed the original code before these augmentations, explicitly training the model to reason about and perform tasks across multiple files during pre-training.
For Neo, we reworked much of the training stack we used for Trinity Large to more efficiently train extremely sparse models at long context lengths. One of the biggest changes was introducing support for fully native low-precision expert training. This led us to develop our own MXFP8 and NVFP4 MoE megakernels, co-designed with the rest of our stack for efficient 72-way EP on the GB300 NVL72.
But making these kernels fast is only half the challenge. The other half is keeping the Blackwells busy, especially at these levels of expert sparsity. We focused on fine-grained communication scheduling and latency hiding in and ar
