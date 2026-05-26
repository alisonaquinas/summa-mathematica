---
title: Neural Networks
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-neural-networks:
    - def:machine-learning-optimization
    - def:machine-learning-regularization
  thm:machine-learning-neural-networks-test:
    - def:machine-learning-neural-networks
exports:
  - def:machine-learning-neural-networks
  - thm:machine-learning-neural-networks-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does a neural network compute, and what does backpropagation update?

## Answer

> [!def] Machine Learning Neural Networks {#def:machine-learning-neural-networks}
> A feedforward neural network composes affine maps and nonlinear activations. For layer $l$, $z^{(l)}=W^{(l)}h^{(l-1)}+b^{(l)}$ and $h^{(l)}=\sigma(z^{(l)})$, with $h^{(0)}=x$. Training adjusts all weights and biases to reduce a loss.

Nonlinearity is essential. Without activations, stacked affine maps collapse to one affine map. Backpropagation applies the chain rule from loss to output layer and then backward through each layer. For squared loss $L={1\over2}(\hat y-y)^2$, a scalar network $\hat y=w_2\sigma(w_1x+b_1)+b_2$ has:

$$
{\partial L\over \partial w_2}=(\hat y-y)\sigma(w_1x+b_1).
$$

Initialization, normalization, learning rate, regularization, and minibatch size affect gradient scale and generalization.

> [!thm] Machine Learning Neural Networks Test {#thm:machine-learning-neural-networks-test}
> A neural-network training description is complete when it states layer shapes, activation functions, loss, forward pass, backward gradients or autodiff target, optimizer loop, and validation diagnostics.
> [!proof]
> Shapes determine legal matrix products. Forward equations define predictions. Backward equations define parameter updates. Validation diagnostics separate optimization from generalization.

> [!example] One-neuron forward and gradient {#ex:09-neural-networks-routine}
> **Problem.** Let $x=2$, $w=3$, $b=-1$, activation ReLU, target $y=4$, and output $\hat y=\max(0,wx+b)$. Compute prediction and squared-loss gradient with respect to $w$.
>
> **Setup.** Pre-activation is $z=3(2)-1=5$, so ReLU derivative is $1$.
>
> **Steps.**
> 1. Prediction is $\hat y=5$.
> 2. Loss is ${1\over2}(5-4)^2=0.5$.
> 3. Gradient is $(\hat y-y)\cdot 1\cdot x=(1)(2)=2$.
>
> **Answer.** A gradient step updates $w\leftarrow w-\eta 2$.
>
> **Check.** If $z<0$, the ReLU derivative would be $0$ and this gradient path would shut off.

> [!example] Training-loop diagnostic {#ex:09-neural-networks-diagnostic}
> **Problem.** Training loss is constant and all ReLU activations in a layer are zero.
>
> **Setup.** Dead ReLUs block gradients.
>
> **Steps.**
> 1. Inspect activation histograms.
> 2. Reduce learning rate or change initialization.
> 3. Consider leaky ReLU or normalization.
>
> **Answer.** The problem is not lack of epochs; it is broken gradient flow.
>
> **Check.** More training repeats the same zero-gradient update.


> [!example] Minibatch shape audit {#ex:09-neural-networks-minibatch-shapes}
> **Problem.** A minibatch has $B=32$ examples with $d=10$ features. The first affine layer has weight matrix $W\in\mathbb R^{10\times 64}$ and bias $b\in\mathbb R^{64}$. What is the hidden activation shape?
>
> **Setup.** Batch data is $X\in\mathbb R^{32\times10}$ and preactivation is $XW+b$.
>
> **Steps.**
> 1. Matrix multiplication gives $XW\in\mathbb R^{32\times64}$.
> 2. Bias broadcasts across the 32 rows.
> 3. Applying an elementwise activation keeps shape $32\times64$.
>
> **Answer.** The hidden minibatch has shape $32\times64$.
>
> **Check.** Most neural-network shape errors come from reversing feature and hidden dimensions.

## Training Loop

1. Sample minibatch.
2. Run forward pass.
3. Compute loss.
4. Backpropagate gradients.
5. Apply optimizer update.
6. Log train loss, validation metric, and gradient/activation statistics.

## Common Failure Mode

The common failure is debugging only final accuracy. Repair by checking shapes, loss scale, gradient norms, activation distributions, and validation curves.
