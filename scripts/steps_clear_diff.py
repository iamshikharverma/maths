# -*- coding: utf-8 -*-
"""Clear, beginner-friendly, detailed step-by-step solutions for all 62 Differentiability cards."""

CLEAR_STEPS_DIFF: dict[str, list[tuple[str, str]]] = {
    "diff-023": [
        (r"Spot the two layers like an onion: outer \(\sin(\cdot)\) and inner \(t = x^2 + 5\).", r"y = \sin t,\qquad t = x^2 + 5"),
        (r"Differentiate the outer layer with respect to \(t\).", r"\frac{dy}{dt} = \cos t"),
        (r"Differentiate the inner layer with respect to \(x\).", r"\frac{dt}{dx} = 2x"),
        (r"Multiply both derivatives (chain rule) and substitute \(t = x^2 + 5\) back in.", r"\frac{dy}{dx} = \cos(x^2 + 5)\cdot 2x = 2x\cos(x^2 + 5)"),
    ],
    "diff-024": [
        (r"Rewrite \(\sin^2(3x + 1)\) as \([\sin(3x + 1)]^2\) so all three layers are obvious: power, function, angle.", r"y = [\sin(3x + 1)]^2"),
        (r"Layer 1 (power): bring down the \(2\) and reduce the exponent to \(1\).", r"2\sin(3x + 1)"),
        (r"Layer 2 (function): multiply by the derivative of \(\sin(\cdot)\), which is \(\cos(\cdot)\).", r"2\sin(3x + 1)\cos(3x + 1)"),
        (r"Layer 3 (angle): multiply by \(\frac{d}{dx}(3x + 1) = 3\), then simplify using \(2\sin u\cos u = \sin 2u\).", r"\frac{dy}{dx} = 3\cdot 2\sin(3x + 1)\cos(3x + 1) = 3\sin(6x + 2)"),
    ],
    "diff-025": [
        (r"Treat the whole bracket \(u = 3x^2 - 9x + 5\) as one box raised to the 9th power.", r"y = u^9,\qquad u = 3x^2 - 9x + 5"),
        (r"Differentiate the outer power first: bring down \(9\) and drop the exponent to \(8\).", r"9(3x^2 - 9x + 5)^8"),
        (r"Multiply by the derivative of the inside bracket \((6x - 9)\).", r"y' = 9(3x^2 - 9x + 5)^8(6x - 9)"),
        (r"Factor out \(3\) from \((6x - 9) = 3(2x - 3)\) and multiply \(9 \times 3 = 27\).", r"y' = 27(3x^2 - 9x + 5)^8(2x - 3)"),
    ],
    "diff-026": [
        (r"Write the square root as a power \(\frac{1}{2}\) so you can apply the chain rule directly.", r"y = (1 + \tan x)^{1/2}"),
        (r"Differentiate the outer power \(\frac{1}{2}\): bring down \(\frac{1}{2}\) and subtract \(1\) from the exponent.", r"\frac{1}{2}(1 + \tan x)^{-1/2} = \frac{1}{2\sqrt{1 + \tan x}}"),
        (r"Multiply by the derivative of the inside \((1 + \tan x)\), which is \(\sec^2 x\).", r"y' = \frac{1}{2\sqrt{1 + \tan x}}\cdot \sec^2 x = \frac{\sec^2 x}{2\sqrt{1 + \tan x}}"),
    ],
    "diff-032": [
        (r"Recall the standard formula \(\frac{d}{du}(\sin^{-1}u) = \frac{1}{\sqrt{1 - u^2}}\) with \(u = x^2\).", r"\frac{dy}{dx} = \frac{1}{\sqrt{1 - (x^2)^2}}\cdot\frac{d}{dx}(x^2)"),
        (r"Simplify \((x^2)^2 = x^4\) inside the square root.", r"\frac{1}{\sqrt{1 - x^4}}"),
        (r"Multiply by the inner derivative \(\frac{d}{dx}(x^2) = 2x\).", r"y' = \frac{2x}{\sqrt{1 - x^4}}"),
    ],
    "diff-033": [
        (r"Recall the derivative of \(\cos^{-1}x\) (remember the minus sign on every 'co-' inverse function!).", r"f'(x) = -\frac{1}{\sqrt{1 - x^2}}"),
        (r"Substitute \(x = \frac{3}{5}\) inside the square root.", r"f'\!\left(\frac{3}{5}\right) = -\frac{1}{\sqrt{1 - \frac{9}{25}}}"),
        (r"Simplify under the root: \(1 - \frac{9}{25} = \frac{16}{25}\), whose square root is \(\frac{4}{5}\).", r"-\frac{1}{\sqrt{16/25}} = -\frac{1}{4/5}"),
        (r"Flip the fraction \(\frac{4}{5}\) to get the exact answer.", r"-\frac{5}{4}"),
    ],
    "diff-034": [
        (r"Apply \(\frac{d}{du}(\tan^{-1}u) = \frac{1}{1 + u^2}\) with \(u = x^2\).", r"y' = \frac{1}{1 + (x^2)^2}\cdot\frac{d}{dx}(x^2)"),
        (r"Multiply by \((x^2)' = 2x\) and simplify \((x^2)^2 = x^4\).", r"y' = \frac{2x}{1 + x^4}"),
        (r"Plug in \(x = 1\) and compute the fraction.", r"y'(1) = \frac{2(1)}{1 + 1^4} = \frac{2}{2} = 1"),
    ],
    "diff-035": [
        (r"Recall \(\frac{d}{dx}(\cot^{-1}x) = -\frac{1}{1 + x^2}\) (same as \(\tan^{-1}x\), just with a minus sign).", r"f'(x) = -\frac{1}{1 + x^2}"),
        (r"Substitute \(x = 2\) carefully.", r"f'(2) = -\frac{1}{1 + 2^2}"),
        (r"Evaluate \(1 + 4 = 5\).", r"-\frac{1}{5}"),
    ],
    "diff-036": [
        (r"Recall \(\frac{d}{dx}(\sec^{-1}x) = \frac{1}{|x|\sqrt{x^2 - 1}}\) — the absolute value \(|x|\) is crucial when \(x\) is negative!", r"f'(x) = \frac{1}{|x|\sqrt{x^2 - 1}}"),
        (r"Plug in \(x = -2\) and evaluate \(|-2| = 2\) (NOT \(-2\)).", r"f'(-2) = \frac{1}{|-2|\sqrt{(-2)^2 - 1}}"),
        (r"Simplify inside the root: \(4 - 1 = 3\).", r"\frac{1}{2\sqrt{3}}"),
    ],
    "diff-037": [
        (r"Recall \(\frac{d}{dx}(\csc^{-1}x) = -\frac{1}{|x|\sqrt{x^2 - 1}}\) (negative of the \(\sec^{-1}x\) formula).", r"f'(x) = -\frac{1}{|x|\sqrt{x^2 - 1}}"),
        (r"Plug in \(x = 2\) and evaluate \(|2| = 2\) and \(2^2 - 1 = 3\).", r"f'(2) = -\frac{1}{2\sqrt{3}}"),
        (r"Double-check the sign: \(\csc^{-1}x\) is decreasing for \(x > 1\), so its derivative must be negative.", r"-\frac{1}{2\sqrt{3}}\quad \checkmark"),
    ],
    "diff-039": [
        (r"Spot the double-angle sine pattern \(\frac{2\tan\theta}{1+\tan^2\theta} = \sin 2\theta\), so substitute \(x = \tan\theta\).", r"\frac{2\tan\theta}{1 + \tan^2\theta} = \sin 2\theta"),
        (r"Because \(|x| < 1\), \(\theta \in (-\frac{\pi}{4}, \frac{\pi}{4})\), so \(2\theta \in (-\frac{\pi}{2}, \frac{\pi}{2})\) and \(\sin^{-1}\sin\) cancels cleanly.", r"y = \sin^{-1}(\sin 2\theta) = 2\theta = 2\tan^{-1}x"),
        (r"Differentiate \(2\tan^{-1}x\) using \(\frac{d}{dx}(\tan^{-1}x) = \frac{1}{1+x^2}\).", r"\frac{dy}{dx} = \frac{2}{1 + x^2}"),
    ],
    "diff-040": [
        (r"Spot the double-angle cosine pattern \(\frac{1-\tan^2\theta}{1+\tan^2\theta} = \cos 2\theta\), so substitute \(x = \tan\theta\).", r"\frac{1 - \tan^2\theta}{1 + \tan^2\theta} = \cos 2\theta"),
        (r"Since \(0 < x < 1\), we have \(\theta \in (0, \frac{\pi}{4})\) and \(2\theta \in (0, \frac{\pi}{2})\), which lies inside the principal range \([0, \pi]\).", r"y = \cos^{-1}(\cos 2\theta) = 2\theta = 2\tan^{-1}x"),
        (r"Differentiate \(2\tan^{-1}x\) with respect to \(x\).", r"\frac{dy}{dx} = \frac{2}{1 + x^2}"),
    ],
    "diff-041": [
        (r"Spot the double-angle tangent pattern \(\frac{2\tan\theta}{1-\tan^2\theta} = \tan 2\theta\), so substitute \(x = \tan\theta\).", r"\frac{2\tan\theta}{1 - \tan^2\theta} = \tan 2\theta"),
        (r"Because \(-1 < x < 1\), we get \(\theta \in (-\frac{\pi}{4}, \frac{\pi}{4})\), so \(2\theta \in (-\frac{\pi}{2}, \frac{\pi}{2})\) and \(\tan^{-1}\tan\) cancels directly.", r"y = \tan^{-1}(\tan 2\theta) = 2\theta = 2\tan^{-1}x"),
        (r"Differentiate \(2\tan^{-1}x\) with respect to \(x\).", r"\frac{dy}{dx} = \frac{2}{1 + x^2}"),
    ],
    "diff-045": [
        (r"Rewrite top and bottom using half-angle identities \(1 - \cos x = 2\sin^2\frac{x}{2}\) and \(1 + \cos x = 2\cos^2\frac{x}{2}\).", r"\sqrt{\frac{1 - \cos x}{1 + \cos x}} = \sqrt{\frac{2\sin^2(x/2)}{2\cos^2(x/2)}} = \left|\tan\frac{x}{2}\right|"),
        (r"Because \(0 < x < \pi\), we have \(0 < \frac{x}{2} < \frac{\pi}{2}\), so \(\tan\frac{x}{2} > 0\) and we drop the absolute value.", r"y = \tan^{-1}\!\left(\tan\frac{x}{2}\right) = \frac{x}{2}"),
        (r"Differentiate \(\frac{x}{2}\) with respect to \(x\).", r"\frac{dy}{dx} = \frac{1}{2}"),
    ],
    "diff-047": [
        (r"Spot \(2x^2 - 1 = 2\cos^2\theta - 1 = \cos 2\theta\), so substitute \(x = \cos\theta\) (with \(\theta = \cos^{-1}x\)).", r"\frac{1}{2\cos^2\theta - 1} = \frac{1}{\cos 2\theta} = \sec 2\theta"),
        (r"Since \(0 < x < \frac{1}{\sqrt{2}}\), \(\theta \in (\frac{\pi}{4}, \frac{\pi}{2})\), so \(2\theta \in (\frac{\pi}{2}, \pi)\) — inside the principal range of \(\sec^{-1}\).", r"y = \sec^{-1}(\sec 2\theta) = 2\theta = 2\cos^{-1}x"),
        (r"Differentiate using \(\frac{d}{dx}(\cos^{-1}x) = -\frac{1}{\sqrt{1 - x^2}}\).", r"\frac{dy}{dx} = 2\left(-\frac{1}{\sqrt{1 - x^2}}\right) = -\frac{2}{\sqrt{1 - x^2}}"),
    ],
    "diff-048": [
        (r"Identify the two factors for the product rule: \(u = e^{-x}\) and \(v = \sin x\).", r"u' = -e^{-x},\qquad v' = \cos x"),
        (r"Plug into the product rule \((uv)' = u'v + uv'\).", r"y' = (-e^{-x})\sin x + e^{-x}\cos x"),
        (r"Factor out the common \(e^{-x}\) and write the positive term first.", r"y' = e^{-x}(\cos x - \sin x)"),
    ],
    "diff-049": [
        (r"Recall the rule for an exponential with base \(a > 0\): \(\frac{d}{dx}(a^x) = a^x\log a\) (never use the power rule \(x\cdot 2^{x-1}\)!).", r"f'(x) = 2^x\log 2"),
        (r"Substitute \(x = 3\).", r"f'(3) = 2^3\log 2"),
        (r"Evaluate \(2^3 = 8\).", r"8\log 2"),
    ],
    "diff-050": [
        (r"Apply the product rule with \(u = e^x\) and \(v = \log x\).", r"y' = e^x\cdot\log x + e^x\cdot\frac{1}{x}"),
        (r"Factor out \(e^x\) to tidy the expression.", r"y' = e^x\left(\log x + \frac{1}{x}\right)"),
        (r"Plug in \(x = 1\) (recall \(\log 1 = 0\) and \(e^1 = e\)).", r"y'(1) = e(0 + 1) = e"),
    ],
    "diff-051": [
        (r"Remember the handy rule: \(\frac{d}{dx}(\log|x|) = \frac{1}{x}\) for ALL \(x \ne 0\) (both positive AND negative!).", r"f'(x) = \frac{1}{x}\quad (x \ne 0)"),
        (r"Verify why for \(x < 0\): \(\log|x| = \log(-x)\), whose derivative is \(\frac{1}{-x}\cdot(-1) = \frac{1}{x}\).", r"\frac{d}{dx}\log(-x) = \frac{-1}{-x} = \frac{1}{x}"),
        (r"Substitute \(x = -5\).", r"f'(-5) = \frac{1}{-5} = -\frac{1}{5}"),
    ],
    "diff-052": [
        (r"Differentiate the outer exponential \(e^u\) first (it reproduces itself!).", r"\frac{d}{dx}(e^{\sin^{-1}x}) = e^{\sin^{-1}x}\cdot\frac{d}{dx}(\sin^{-1}x)"),
        (r"Multiply by the inner derivative \(\frac{d}{dx}(\sin^{-1}x) = \frac{1}{\sqrt{1 - x^2}}\).", r"y' = e^{\sin^{-1}x}\cdot\frac{1}{\sqrt{1 - x^2}}"),
        (r"Combine into a single neat fraction.", r"y' = \frac{e^{\sin^{-1}x}}{\sqrt{1 - x^2}}"),
    ],
    "diff-053": [
        (r"Apply the chain rule: derivative of \(\log u\) is \(\frac{1}{u}\cdot u'\), with \(u = \sin x\).", r"y' = \frac{1}{\sin x}\cdot\frac{d}{dx}(\sin x)"),
        (r"Substitute \((\sin x)' = \cos x\).", r"y' = \frac{\cos x}{\sin x}"),
        (r"Simplify using \(\frac{\cos x}{\sin x} = \cot x\).", r"y' = \cot x"),
    ],
    "diff-054": [
        (r"Expand the log product first using \(\log(AB) = \log A + \log B\) so differentiating is effortless.", r"y = \log(x^2) + \log(e^{3x})"),
        (r"Pull powers down: \(\log(x^2) = 2\log x\) and \(\log(e^{3x}) = 3x\).", r"y = 2\log x + 3x"),
        (r"Differentiate term by term.", r"y' = \frac{2}{x} + 3"),
        (r"Plug in \(x = 2\).", r"y'(2) = \frac{2}{2} + 3 = 1 + 3 = 4"),
    ],
    "diff-055": [
        (r"Split the log quotient using \(\log\frac{A}{B} = \log A - \log B\) instead of using the messy quotient rule.", r"y = \log(x + 1) - \log(x - 1)"),
        (r"Differentiate each term easily.", r"y' = \frac{1}{x + 1} - \frac{1}{x - 1}"),
        (r"Plug in \(x = 2\) directly.", r"y'(2) = \frac{1}{3} - \frac{1}{1} = \frac{1 - 3}{3} = -\frac{2}{3}"),
    ],
    "diff-056": [
        (r"Use the log power rule \(\log(x^3) = 3\log x\) before differentiating.", r"y = 3\log x"),
        (r"Pull out the constant \(3\) and differentiate \(\log x\).", r"y' = 3\cdot\frac{1}{x}"),
        (r"Notice the direct chain rule gives the exact same result: \(\frac{3x^2}{x^3} = \frac{3}{x}\).", r"y' = \frac{3}{x}"),
    ],
    "diff-057": [
        (r"Derivative formulas only work directly on base \(e\), so change base using \(\log_a x = \frac{\log x}{\log a}\).", r"y = \frac{\log x}{\log 10}"),
        (r"Remember \(\frac{1}{\log 10}\) is just a constant number, so pull it outside.", r"y' = \frac{1}{\log 10}\cdot\frac{d}{dx}(\log x)"),
        (r"Substitute \((\log x)' = \frac{1}{x}\).", r"\frac{dy}{dx} = \frac{1}{x\log 10}"),
    ],
    "diff-058": [
        (r"Both base and exponent contain \(x\), so take natural log of both sides to drop the exponent down.", r"\log y = \sin x\cdot\log x"),
        (r"Differentiate both sides with respect to \(x\) (use the product rule on the right).", r"\frac{1}{y}\frac{dy}{dx} = (\cos x)\log x + \sin x\cdot\frac{1}{x}"),
        (r"Multiply both sides by \(y = x^{\sin x}\) to isolate \(\frac{dy}{dx}\).", r"\frac{dy}{dx} = x^{\sin x}\left(\cos x\log x + \frac{\sin x}{x}\right)"),
    ],
    "diff-059": [
        (r"Take natural log of both sides so the exponent \(x\) drops in front.", r"\log f(x) = x\log x"),
        (r"Differentiate using implicit differentiation on the left and product rule on the right.", r"\frac{f'(x)}{f(x)} = (1)\log x + x\cdot\frac{1}{x} = \log x + 1"),
        (r"Multiply by \(f(x) = x^x\) to get the formula \(f'(x) = x^x(1 + \log x)\).", r"f'(x) = x^x(1 + \log x)"),
        (r"Plug in \(x = e\) (using \(\log e = 1\)).", r"f'(e) = e^e(1 + 1) = 2e^e"),
    ],
    "diff-060": [
        (r"Taking log turns this 4-factor product into an easy sum of four logarithms.", r"\log f(x) = \log(1+x) + \log(1+x^2) + \log(1+x^4) + \log(1+x^8)"),
        (r"Differentiate term by term using \(\frac{u'}{u}\).", r"\frac{f'(x)}{f(x)} = \frac{1}{1+x} + \frac{2x}{1+x^2} + \frac{4x^3}{1+x^4} + \frac{8x^7}{1+x^8}"),
        (r"Plug in \(x = 1\): every denominator equals \(2\), and \(f(1) = 2\cdot 2\cdot 2\cdot 2 = 16\).", r"\frac{f'(1)}{16} = \frac{1 + 2 + 4 + 8}{2} = \frac{15}{2}"),
        (r"Multiply both sides by \(16\).", r"f'(1) = 16\cdot\frac{15}{2} = 120"),
    ],
    "diff-068": [
        (r"Pull out the constant \(8\) and apply the product rule to \(x^3\) and \(\log_e x\).", r"\frac{dy}{dx} = 8\left[x^3\cdot\frac{d}{dx}(\log_e x) + \log_e x\cdot\frac{d}{dx}(x^3)\right]"),
        (r"Plug in \((\log_e x)' = \frac{1}{x}\) and \((x^3)' = 3x^2\).", r"8\left[x^3\cdot\frac{1}{x} + 3x^2\log_e x\right] = 8\left[x^2 + 3x^2\log_e x\right]"),
        (r"Factor out the common \(x^2\) to tidy the answer.", r"8x^2(1 + 3\log_e x)"),
    ],
    "diff-069": [
        (r"Use \(\log\frac{A}{B} = \log A - \log B\) to split the fraction into two easy logs.", r"y = \log_e(1 + \sqrt{x}) - \log_e(1 - \sqrt{x})"),
        (r"Differentiate each term using the chain rule (remember \((\sqrt{x})' = \frac{1}{2\sqrt{x}}\)).", r"\frac{dy}{dx} = \frac{1}{1+\sqrt{x}}\cdot\frac{1}{2\sqrt{x}} - \frac{1}{1-\sqrt{x}}\cdot\left(-\frac{1}{2\sqrt{x}}\right)"),
        (r"Factor out \(\frac{1}{2\sqrt{x}}\) and combine the two fractions over \((1+\sqrt{x})(1-\sqrt{x}) = 1 - x\).", r"\frac{1}{2\sqrt{x}}\cdot\frac{(1 - \sqrt{x}) + (1 + \sqrt{x})}{1 - x} = \frac{1}{2\sqrt{x}}\cdot\frac{2}{1 - x}"),
        (r"Cancel the \(2\)'s to get the clean final result.", r"\frac{1}{\sqrt{x}(1 - x)}"),
    ],
    "diff-070": [
        (r"Variable appears in both base and exponent, so take \(\log_e\) of both sides.", r"\log_e y = \log_e x\cdot\log_e(\sin x)"),
        (r"Differentiate implicitly on the left and apply the product rule on the right.", r"\frac{1}{y}\frac{dy}{dx} = \frac{1}{x}\log_e(\sin x) + \log_e x\cdot\frac{\cos x}{\sin x}"),
        (r"Simplify \(\frac{\cos x}{\sin x} = \cot x\) and multiply both sides by \(y = (\sin x)^{\log_e x}\).", r"\frac{dy}{dx} = (\sin x)^{\log_e x}\left(\frac{\log_e(\sin x)}{x} + \log_e x\cot x\right)"),
    ],
    "diff-071": [
        (r"Substitute \(x^2 = \cos 2\theta\) (so \(2\theta = \cos^{-1}(x^2)\)); this turns \(\sqrt{1+x^2} = \sqrt{2}\cos\theta\) and \(\sqrt{1-x^2} = \sqrt{2}\sin\theta\).", r"\frac{\sqrt{2}(\cos\theta + \sin\theta)}{\sqrt{2}(\cos\theta - \sin\theta)} = \frac{\cos\theta + \sin\theta}{\cos\theta - \sin\theta}"),
        (r"Divide top and bottom by \(\cos\theta\) to recognize \(\tan(\frac{\pi}{4} + \theta)\).", r"\frac{1 + \tan\theta}{1 - \tan\theta} = \tan\!\left(\frac{\pi}{4} + \theta\right)"),
        (r"Since \(0 < |x| < 1\), \(\theta \in (0, \frac{\pi}{4})\), so cancel \(\tan^{-1}\) and \(\tan\).", r"y = \frac{\pi}{4} + \theta = \frac{\pi}{4} + \frac{1}{2}\cos^{-1}(x^2)"),
        (r"Differentiate using \((\cos^{-1}(x^2))' = -\frac{2x}{\sqrt{1 - x^4}}\).", r"\frac{dy}{dx} = 0 + \frac{1}{2}\left(-\frac{2x}{\sqrt{1 - x^4}}\right) = -\frac{x}{\sqrt{1 - x^4}}"),
    ],
    "diff-072": [
        (r"Recognize the tangent addition pattern: \(1 = \tan\frac{\pi}{4}\), so put \(x = \tan\theta\).", r"\frac{1 + x}{1 - x} = \frac{\tan(\pi/4) + \tan\theta}{1 - \tan(\pi/4)\tan\theta} = \tan\!\left(\frac{\pi}{4} + \theta\right)"),
        (r"Since \(x < 1\), \(\frac{\pi}{4} + \theta \in (-\frac{\pi}{4}, \frac{\pi}{2})\), so cancel \(\tan^{-1}\) and \(\tan\).", r"y = \frac{\pi}{4} + \theta = \frac{\pi}{4} + \tan^{-1}x"),
        (r"Differentiate term by term (constant \(\frac{\pi}{4}\) disappears).", r"\frac{dy}{dx} = \frac{1}{1 + x^2}"),
    ],
    "diff-073": [
        (r"Substitute \(x = \tan\theta\); since \(|x| < 1\) (here \(x = \frac{1}{2}\)), \(\frac{2\tan\theta}{1+\tan^2\theta} = \sin 2\theta\) simplifies cleanly.", r"y = \sin^{-1}(\sin 2\theta) = 2\theta = 2\tan^{-1}x"),
        (r"Differentiate with respect to \(x\).", r"\frac{dy}{dx} = \frac{2}{1 + x^2}"),
        (r"Plug in \(x = \frac{1}{2}\) and simplify the denominator \(1 + \frac{1}{4} = \frac{5}{4}\).", r"\frac{2}{1 + 1/4} = \frac{2}{5/4} = \frac{8}{5}"),
    ],
    "diff-074": [
        (r"Find each principal value inside its own standard range: \(\sin^{-1} \in [-\frac{\pi}{2}, \frac{\pi}{2}]\), \(\cos^{-1} \in [0, \pi]\), \(\tan^{-1} \in (-\frac{\pi}{2}, \frac{\pi}{2})\).", r"\sin^{-1}\!\left(-\frac{1}{2}\right) = -\frac{\pi}{6}"),
        (r"Find \(\cos^{-1}\!\left(-\frac{1}{2}\right)\): since cosine is negative in Quadrant II, take \(\pi - \frac{\pi}{3}\).", r"\cos^{-1}\!\left(-\frac{1}{2}\right) = \frac{2\pi}{3}"),
        (r"Find \(\tan^{-1}(-1)\) and add all three values over denominator \(12\) (or \(6\)).", r"-\frac{\pi}{6} + \frac{2\pi}{3} - \frac{\pi}{4} = \frac{-2\pi + 8\pi - 3\pi}{12} = \frac{3\pi}{12} = \frac{\pi}{4}"),
    ],
    "diff-075": [
        (r"Divide numerator and denominator by \(\cos x\) (which is positive on \(-\frac{\pi}{4} < x < \frac{\pi}{4}\)).", r"\frac{\cos x + \sin x}{\cos x - \sin x} = \frac{1 + \tan x}{1 - \tan x}"),
        (r"Rewrite \(1 = \tan\frac{\pi}{4}\) to collapse it with \(\tan(A + B)\).", r"\tan\!\left(\frac{\pi}{4} + x\right)"),
        (r"Since \(0 < \frac{\pi}{4} + x < \frac{\pi}{2}\), cancel \(\tan^{-1}\) and \(\tan\).", r"y = \frac{\pi}{4} + x"),
        (r"Differentiate with respect to \(x\).", r"\frac{dy}{dx} = 1"),
    ],
    "diff-076": [
        (r"Differentiate each of the three terms separately (never mix up power rule, exponential rule, and \(x^x\)!).", r"\frac{d}{dx}(x^2) = 2x,\qquad \frac{d}{dx}(2^x) = 2^x\log 2,\qquad \frac{d}{dx}(x^x) = x^x(1 + \log x)"),
        (r"Add the three derivatives together.", r"\frac{dy}{dx} = 2x + 2^x\log 2 + x^x(1 + \log x)"),
        (r"Plug in \(x = 1\) (using \(2^1 = 2\), \(1^1 = 1\), and \(\log 1 = 0\)).", r"2(1) + 2\log 2 + 1(1 + 0) = 3 + 2\log 2"),
    ],
    "diff-077": [
        (r"Start with the complementary identity \(\cos^{-1}u = \frac{\pi}{2} - \sin^{-1}u\) using \(u = \frac{2x}{1+x^2}\).", r"y = \frac{\pi}{2} - \sin^{-1}\!\left(\frac{2x}{1 + x^2}\right)"),
        (r"For \(-1 < x < 1\), substituting \(x = \tan\theta\) simplifies \(\sin^{-1}\!\left(\frac{2x}{1+x^2}\right) = 2\tan^{-1}x\).", r"y = \frac{\pi}{2} - 2\tan^{-1}x"),
        (r"Differentiate term by term (the constant \(\frac{\pi}{2}\) drops out).", r"\frac{dy}{dx} = -\frac{2}{1 + x^2}"),
    ],
    "diff-imp-001": [
        (r"Write \(y = [\sin(2x + 1)]^3\) and peel off from the outside inward: power, then function, then angle.", r"\text{POWER} \longrightarrow \text{FUNCTION} \longrightarrow \text{ANGLE}"),
        (r"Layer 1 (power): differentiate \((\cdot)^3\) leaving the inside untouched.", r"3\sin^2(2x + 1)"),
        (r"Layer 2 (function): multiply by the derivative of \(\sin(\cdot)\), which is \(\cos(\cdot)\).", r"3\sin^2(2x + 1)\cos(2x + 1)"),
        (r"Layer 3 (angle): multiply by \(\frac{d}{dx}(2x + 1) = 2\) and collect constants.", r"\frac{dy}{dx} = 6\sin^2(2x + 1)\cos(2x + 1)"),
    ],
    "diff-imp-002": [
        (r"Spot the triple-angle sine pattern \(3x - 4x^3\) and substitute \(x = \sin\theta\) (so \(\theta = \sin^{-1}x\)).", r"3x - 4x^3 = 3\sin\theta - 4\sin^3\theta = \sin 3\theta"),
        (r"Since \(x \in (-\frac{1}{2}, \frac{1}{2})\), we have \(\theta \in (-\frac{\pi}{6}, \frac{\pi}{6})\), so \(3\theta \in (-\frac{\pi}{2}, \frac{\pi}{2})\).", r"y = \sin^{-1}(\sin 3\theta) = 3\theta = 3\sin^{-1}x"),
        (r"Differentiate \(3\sin^{-1}x\) with respect to \(x\).", r"\frac{dy}{dx} = \frac{3}{\sqrt{1 - x^2}}"),
    ],
    "diff-imp-003": [
        (r"Whenever you see \(\sqrt{\frac{a+x}{a-x}}\), substitute \(x = a\cos 2\theta\) so the \(a\)'s cancel and half-angles appear.", r"\sqrt{\frac{a(1 + \cos 2\theta)}{a(1 - \cos 2\theta)}} = \sqrt{\frac{2\cos^2\theta}{2\sin^2\theta}} = \cot\theta"),
        (r"Turn \(\cot\theta\) into \(\tan(\frac{\pi}{2} - \theta)\) so \(\tan^{-1}\) cancels cleanly (with \(2\theta = \cos^{-1}(x/a)\)).", r"y = \frac{\pi}{2} - \theta = \frac{\pi}{2} - \frac{1}{2}\cos^{-1}\!\left(\frac{x}{a}\right)"),
        (r"Differentiate using the chain rule and remember the minus sign on \(\cos^{-1}\).", r"\frac{dy}{dx} = -\frac{1}{2}\left(-\frac{1/a}{\sqrt{1 - x^2/a^2}}\right)"),
        (r"Simplify \(\frac{1/a}{\sqrt{(a^2-x^2)/a^2}} = \frac{1}{\sqrt{a^2-x^2}}\) (for \(a > 0\)).", r"\frac{dy}{dx} = \frac{1}{2\sqrt{a^2 - x^2}}"),
    ],
    "diff-imp-004": [
        (r"Never take \(\log\) across a sum! Instead name the three pieces \(u = y^x\), \(v = x^y\), \(w = x^x\) so \(u + v + w = a^b\).", r"\frac{du}{dx} + \frac{dv}{dx} + \frac{dw}{dx} = 0\quad (a^b \text{ is constant})"),
        (r"Differentiate \(u = y^x\) via \(\log u = x\log y\): \(\frac{u'}{u} = \frac{x}{y}y' + \log y\).", r"\frac{du}{dx} = x y^{x-1}\frac{dy}{dx} + y^x\log y"),
        (r"Differentiate \(v = x^y\) via \(\log v = y\log x\) and \(w = x^x\) via \(\log w = x\log x\).", r"\frac{dv}{dx} = y x^{y-1} + x^y\log x\,\frac{dy}{dx},\qquad \frac{dw}{dx} = x^x(1 + \log x)"),
        (r"Put all three into \(u' + v' + w' = 0\) and group \(\frac{dy}{dx}\) terms on the left.", r"\bigl(x y^{x-1} + x^y\log x\bigr)\frac{dy}{dx} = -\bigl(y^x\log y + y x^{y-1} + x^x(1 + \log x)\bigr)"),
        (r"Divide by the coefficient of \(\frac{dy}{dx}\).", r"\frac{dy}{dx} = -\frac{y^x\log y + y x^{y-1} + x^x(1 + \log x)}{x y^{x-1} + x^y\log x}"),
    ],
    "diff-imp-005": [
        (r"Split \(2^{x+1} = 2\cdot 2^x\) and rewrite \(4^x = (2^x)^2\) to spot the double-angle sine formula.", r"y = \sin^{-1}\!\left(\frac{2\cdot 2^x}{1 + (2^x)^2}\right)"),
        (r"Substitute \(2^x = \tan\theta\); since \(2^x < 1\), \(\theta \in (0, \frac{\pi}{4})\) and \(2\theta \in (0, \frac{\pi}{2})\).", r"y = \sin^{-1}(\sin 2\theta) = 2\theta = 2\tan^{-1}(2^x)"),
        (r"Differentiate using the chain rule and \(\frac{d}{dx}(2^x) = 2^x\log 2\).", r"\frac{dy}{dx} = 2\cdot\frac{1}{1 + (2^x)^2}\cdot 2^x\log 2"),
        (r"Combine \(2\cdot 2^x = 2^{x+1}\) and \((2^x)^2 = 4^x\).", r"\frac{dy}{dx} = \frac{2^{x+1}\log 2}{1 + 4^x}"),
    ],
    "diff-imp-006": [
        (r"Recognize \(\frac{3x-x^3}{1-3x^2}\) as the triple-angle tangent formula, so substitute \(x = \tan\theta\).", r"\frac{3\tan\theta - \tan^3\theta}{1 - 3\tan^2\theta} = \tan 3\theta"),
        (r"Since \(|x| < \frac{1}{\sqrt{3}}\), we have \(\theta \in (-\frac{\pi}{6}, \frac{\pi}{6})\), so \(3\theta \in (-\frac{\pi}{2}, \frac{\pi}{2})\).", r"y = \tan^{-1}(\tan 3\theta) = 3\theta = 3\tan^{-1}x"),
        (r"Differentiate \(3\tan^{-1}x\) with respect to \(x\).", r"\frac{dy}{dx} = \frac{3}{1 + x^2}"),
    ],
    "diff-imp-007": [
        (r"Taking natural log turns the square root into a factor \(\frac{1}{2}\), products into \(+\), and division into \(-\).", r"\log y = \frac{1}{2}\bigl[\log(x-3) + \log(x^2+4) - \log(3x^2+4x+5)\bigr]"),
        (r"Differentiate every term implicitly using \((\log u)' = \frac{u'}{u}\).", r"\frac{1}{y}\frac{dy}{dx} = \frac{1}{2}\left[\frac{1}{x-3} + \frac{2x}{x^2+4} - \frac{6x+4}{3x^2+4x+5}\right]"),
        (r"Multiply both sides by \(y\) to isolate \(\frac{dy}{dx}\).", r"\frac{dy}{dx} = \frac{y}{2}\left[\frac{1}{x-3} + \frac{2x}{x^2+4} - \frac{6x+4}{3x^2+4x+5}\right]"),
        (r"Replace \(y\) with the original square-root expression.", r"\frac{dy}{dx} = \frac{1}{2}\sqrt{\frac{(x-3)(x^2+4)}{3x^2+4x+5}}\left[\frac{1}{x-3} + \frac{2x}{x^2+4} - \frac{6x+4}{3x^2+4x+5}\right]"),
    ],
    "diff-imp-008": [
        (r"Variable appears in both base and exponent, so take natural log of both sides first.", r"\log y = \sin x\cdot\log(\sin x)"),
        (r"Differentiate using the product rule (plus the chain rule on \(\log(\sin x)\)).", r"\frac{1}{y}\frac{dy}{dx} = (\cos x)\log(\sin x) + \sin x\cdot\frac{\cos x}{\sin x}"),
        (r"Cancel \(\sin x\) in the second term and factor out \(\cos x\).", r"\frac{1}{y}\frac{dy}{dx} = \cos x\bigl(1 + \log\sin x\bigr)"),
        (r"Multiply both sides by \(y = (\sin x)^{\sin x}\).", r"\frac{dy}{dx} = (\sin x)^{\sin x}\cos x\,(1 + \log\sin x)"),
    ],
    "diff-imp-009": [
        (r"Take natural log of both sides to bring the exponent \(\cos x\) down in front.", r"\log y = \cos x\cdot\log(\log x)"),
        (r"Differentiate using the product rule, remembering \(\frac{d}{dx}\log(\log x) = \frac{1}{\log x}\cdot\frac{1}{x}\).", r"\frac{1}{y}\frac{dy}{dx} = (-\sin x)\log(\log x) + \cos x\cdot\frac{1}{x\log x}"),
        (r"Multiply both sides by \(y = (\log x)^{\cos x}\) and put the positive term first.", r"\frac{dy}{dx} = (\log x)^{\cos x}\left[\frac{\cos x}{x\log x} - \sin x\log(\log x)\right]"),
    ],
    "diff-imp-010": [
        (r"Put \(x = \tan\theta\) to turn \(\frac{1-x^2}{1+x^2}\) into \(\cos 2\theta\).", r"\frac{1 - \tan^2\theta}{1 + \tan^2\theta} = \cos 2\theta"),
        (r"Because \(\sin^{-1}\) sits outside, convert cosine to sine via \(\cos 2\theta = \sin(\frac{\pi}{2} - 2\theta)\).", r"y = \sin^{-1}\!\left(\sin\!\left(\frac{\pi}{2} - 2\theta\right)\right)"),
        (r"For \(0 < x < 1\), \(\theta \in (0, \frac{\pi}{4})\), so \(\frac{\pi}{2} - 2\theta \in (0, \frac{\pi}{2})\) and \(\sin^{-1}\sin\) cancels cleanly.", r"y = \frac{\pi}{2} - 2\theta = \frac{\pi}{2} - 2\tan^{-1}x"),
        (r"Differentiate term by term.", r"\frac{dy}{dx} = -\frac{2}{1 + x^2}"),
    ],
    "diff-imp-011": [
        (r"Match the inside function to the outside by using \(\sin x = \cos\!\left(\frac{\pi}{2} - x\right)\).", r"y = \cos^{-1}\!\left(\cos\!\left(\frac{\pi}{2} - x\right)\right)"),
        (r"Check the range: since \(x \in (-\frac{\pi}{2}, \frac{\pi}{2})\), \(\frac{\pi}{2} - x \in (0, \pi)\), which lies inside the range of \(\cos^{-1}\).", r"y = \frac{\pi}{2} - x"),
        (r"Differentiate \(\frac{\pi}{2} - x\) with respect to \(x\).", r"\frac{dy}{dx} = -1"),
    ],
    "diff-imp-012": [
        (r"Apply half-angle identities \(\sin x = 2\sin\frac{x}{2}\cos\frac{x}{2}\) and \(1 + \cos x = 2\cos^2\frac{x}{2}\).", r"\frac{\sin x}{1 + \cos x} = \frac{2\sin(x/2)\cos(x/2)}{2\cos^2(x/2)} = \tan\frac{x}{2}"),
        (r"Check the range: \(-\pi < x < \pi\) gives \(-\frac{\pi}{2} < \frac{x}{2} < \frac{\pi}{2}\), so \(\tan^{-1}\tan\) cancels directly.", r"y = \tan^{-1}\!\left(\tan\frac{x}{2}\right) = \frac{x}{2}"),
        (r"Differentiate \(\frac{x}{2}\) with respect to \(x\).", r"\frac{dy}{dx} = \frac{1}{2}"),
    ],
    "diff-imp-013": [
        (r"Apply the product rule first with \(u = \cos(x^3)\) and \(v = \sin^2(x^5)\).", r"\frac{dy}{dx} = u'\sin^2(x^5) + \cos(x^3)v'"),
        (r"Differentiate \(u\) using the chain rule: outer cosine, inner \(x^3\).", r"u' = -\sin(x^3)\cdot 3x^2 = -3x^2\sin(x^3)"),
        (r"Differentiate \(v\) using power-function-angle: outer square, middle sine, inner \(x^5\).", r"v' = 2\sin(x^5)\cos(x^5)\cdot 5x^4 = 5x^4\sin(2x^5)"),
        (r"Substitute \(u'\) and \(v'\) back and put the positive term first.", r"\frac{dy}{dx} = 5x^4\cos(x^3)\sin(2x^5) - 3x^2\sin(x^3)\sin^2(x^5)"),
    ],
    "diff-imp-014": [
        (r"Convert base \(7\) to natural base \(e\) using \(\log_7 u = \frac{\log u}{\log 7}\).", r"y = \frac{\log(\log x)}{\log 7}"),
        (r"Pull out the constant \(\frac{1}{\log 7}\) and apply the chain rule to \(\log(\log x)\).", r"\frac{dy}{dx} = \frac{1}{\log 7}\cdot\frac{1}{\log x}\cdot\frac{d}{dx}(\log x)"),
        (r"Multiply by \(\frac{d}{dx}(\log x) = \frac{1}{x}\) and combine denominators.", r"\frac{dy}{dx} = \frac{1}{x\log x\cdot\log 7}"),
    ],
    "diff-imp-015": [
        (r"Identify \(u = \sin(ax+b)\) and \(v = \cos(cx+d)\), and differentiate each using the chain rule.", r"u' = a\cos(ax+b),\qquad v' = -c\sin(cx+d)"),
        (r"Substitute into the quotient rule \(\frac{u'v - uv'}{v^2}\) (mind the double minus sign!).", r"\frac{dy}{dx} = \frac{a\cos(ax+b)\cos(cx+d) + c\sin(ax+b)\sin(cx+d)}{\cos^2(cx+d)}"),
        (r"Split into two fractions and cancel one \(\cos(cx+d)\) in the first term.", r"a\cos(ax+b)\frac{1}{\cos(cx+d)} + c\sin(ax+b)\frac{\sin(cx+d)}{\cos(cx+d)}\cdot\frac{1}{\cos(cx+d)}"),
        (r"Rewrite using \(\sec\) and \(\tan\).", r"\frac{dy}{dx} = a\cos(ax+b)\sec(cx+d) + c\sin(ax+b)\tan(cx+d)\sec(cx+d)"),
    ],
    "diff-imp-016": [
        (r"Rewrite both square roots as fractional exponents so the chain-rule power formula applies cleanly.", r"y = (3x + 2)^{1/2} + (2x^2 + 4)^{-1/2}"),
        (r"Differentiate the first term (inner derivative is \(3\)).", r"\frac{1}{2}(3x+2)^{-1/2}\cdot 3 = \frac{3}{2\sqrt{3x+2}}"),
        (r"Differentiate the second term (inner derivative is \(4x\), and \(-\frac{1}{2}\cdot 4x = -2x\)).", r"-\frac{1}{2}(2x^2+4)^{-3/2}\cdot 4x = -\frac{2x}{(2x^2+4)^{3/2}}"),
        (r"Combine both derivatives.", r"\frac{dy}{dx} = \frac{3}{2\sqrt{3x+2}} - \frac{2x}{(2x^2+4)^{3/2}}"),
    ],
    "diff-imp-017": [
        (r"Differentiate \(e^{\sec^2 x}\) in three layers: exponential, square, and \(\sec x\).", r"\frac{d}{dx}\bigl(e^{\sec^2 x}\bigr) = e^{\sec^2 x}\cdot 2\sec x\cdot(\sec x\tan x)"),
        (r"Multiply \(\sec x\cdot\sec x = \sec^2 x\) to simplify the first term.", r"2\sec^2 x\tan x\,e^{\sec^2 x}"),
        (r"Differentiate \(3\cos^{-1}x\) (remember the minus sign!) and add both parts.", r"\frac{dy}{dx} = 2\sec^2 x\tan x\,e^{\sec^2 x} - \frac{3}{\sqrt{1 - x^2}}"),
    ],
    "diff-imp-018": [
        (r"Layer 1 (\(\log\)): take the reciprocal of the inside \(\cos e^x\).", r"\frac{1}{\cos e^x}\cdot\frac{d}{dx}(\cos e^x)"),
        (r"Layer 2 (\(\cos\)) and Layer 3 (\(e^x\)): multiply by \(-\sin e^x\) and then by \(e^x\).", r"\frac{1}{\cos e^x}\cdot(-\sin e^x)\cdot e^x"),
        (r"Simplify \(-\frac{\sin e^x}{\cos e^x} = -\tan(e^x)\) and put \(e^x\) first.", r"\frac{dy}{dx} = -e^x\tan(e^x)"),
    ],
    "diff-imp-019": [
        (r"Layer 1 (outer sine): change \(\sin\) to \(\cos\) while keeping \(\cos(x^2)\) unchanged.", r"\cos(\cos(x^2))\cdot\frac{d}{dx}[\cos(x^2)]"),
        (r"Layer 2 (middle cosine): change \(\cos\) to \(-\sin\) while keeping \(x^2\) unchanged.", r"\cos(\cos(x^2))\cdot[-\sin(x^2)]\cdot\frac{d}{dx}(x^2)"),
        (r"Layer 3 (inner \(x^2\)): multiply by \(2x\), and move \(-2x\) to the front.", r"\frac{dy}{dx} = -2x\sin(x^2)\cos(\cos(x^2))"),
    ],
}
