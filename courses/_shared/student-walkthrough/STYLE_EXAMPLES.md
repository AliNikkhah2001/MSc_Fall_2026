# Style examples (do this / not that)

## Forbidden vs required

### ❌ Machine / cheat-sheet

> By Jensen’s inequality, KL ≥ 0. By the Gaussian KL lemma,
> \(\mathrm{KL}=\frac12\sum(\mu^2+\sigma^2-1-\log\sigma^2)\). □

### ✅ Master’s walkthrough

> **What is this asking?** I need a number that says “how different is \(q\) from
> the standard normal,” and it should be zero only when they match.
>
> **Warm-up.** One dimension, \(q=\mathcal{N}(0,1)\). Then the log-density ratio
> is identically 0, so the average is 0. Good — our formula must give 0 here.
>
> **Steps.** Write
> \(\mathrm{KL}(q\|p)=\mathbb{E}_{z\sim q}[\log q(z)-\log p(z)]\).
> *Why that order?* Average under \(q\), because \(q\) is the distribution I’m
> actually sampling from (the encoder). Plug in the two Gaussian log-densities,
> cancel the \(\log(2\pi)\) terms, and complete the square / collect
> \(\mu^2+\sigma^2-1-\log\sigma^2\).
>
> **What if** \(\sigma\to 0\)? The \(-\log\sigma^2\) term blows up — *why?* a
> spike cannot look like a wide prior.
>
> **Final.** For diagonal \(q\) vs \(\mathcal{N}(0,I)\),
> \(\mathrm{KL}=\frac12\sum_j(\mu_j^2+\sigma_j^2-1-\log\sigma_j^2)\).

---

## Teaching slide fragment

```html
<aside class="box think"><p class="box-title">What is this asking?</p>
<p>…</p></aside>
<aside class="box example"><p class="box-title">Warm-up</p>
<p>Try d=1 / n=2 / ε=0 …</p></aside>
<p>Main derivation with display math…</p>
<aside class="box intuition"><p class="box-title">Why this step</p>
<p><em>…</em></p></aside>
<aside class="box whatif"><p class="box-title">Corner / what if</p>
<p>…</p></aside>
<aside class="box practice"><p class="box-title">Practice</p>
<p>…</p></aside>
<aside class="box hwq"><p class="box-title">Sample from homework</p>
<p>…</p></aside>
<aside class="box result"><p class="box-title">Takeaway</p>
<p>…</p></aside>
```

---

## Hard rules (checklist before saving)

- [ ] Final answer is **not** in the first screenful
- [ ] No “by Theorem/Lemma …” unless the proof/derivation is written here
- [ ] Every algebraic jump has a *why* or a one-line justification
- [ ] At least one toy/simple case
- [ ] At least one corner case or what-if
- [ ] Tone sounds like study notes, not a polished paper abstract
