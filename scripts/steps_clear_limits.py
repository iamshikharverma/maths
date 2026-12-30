# -*- coding: utf-8 -*-
"""Clear, beginner-friendly step-by-step solutions for all 96 Limits & Derivatives cards."""

CLEAR_STEPS_LIMITS: dict[str, list[tuple[str, str]]] = {
    "lim-001": [
        (r"For a piecewise function, the two-sided limit at \(x = 1\) exists only if the left-hand limit (LHL) equals the right-hand limit (RHL).", r"\text{LHL} = \lim_{x \to 1^-} f(x),\qquad \text{RHL} = \lim_{x \to 1^+} f(x)"),
        (r"When \(x\) approaches \(1\) from the left (\(x \le 1\)), use the top rule \(f(x) = x^2\).", r"\text{LHL} = \lim_{x \to 1^-} x^2 = 1^2 = 1"),
        (r"When \(x\) approaches \(1\) from the right (\(x > 1\)), use the bottom rule \(f(x) = 2x - 1\).", r"\text{RHL} = \lim_{x \to 1^+} (2x - 1) = 2(1) - 1 = 1"),
        (r"Since \(\text{LHL} = \text{RHL} = 1\), the limit exists and equals \(1\).", r"\lim_{x \to 1} f(x) = 1"),
    ],
    "lim-002": [
        (r"A polynomial is smooth everywhere, so by the sum/difference law of limits we take the limit of each term separately.", r"\lim_{x \to 1} x^3 - \lim_{x \to 1} x^2 + \lim_{x \to 1} 1"),
        (r"Substitute \(x = 1\) directly into each term.", r"1^3 - 1^2 + 1 = 1 - 1 + 1"),
        (r"Simplify the arithmetic to get the limit.", r"1"),
    ],
    "lim-003": [
        (r"By the product law of limits, evaluate each factor's limit separately and multiply them.", r"\left(\lim_{x \to 2} (x^2 + 1)\right)\cdot\left(\lim_{x \to 2} (3x - 2)\right)"),
        (r"Substitute \(x = 2\) into the first factor: \(2^2 + 1 = 5\).", r"2^2 + 1 = 4 + 1 = 5"),
        (r"Substitute \(x = 2\) into the second factor: \(3(2) - 2 = 4\).", r"3(2) - 2 = 6 - 2 = 4"),
        (r"Multiply the two results together.", r"5 \times 4 = 20"),
    ],
    "lim-005": [
        (r"Always check the denominator first so we know we are not dividing by \(0\).", r"\lim_{x \to 4} (x - 2) = 4 - 2 = 2 \ne 0"),
        (r"Since the denominator limit is nonzero, apply the quotient law of limits.", r"\frac{\lim_{x \to 4} (4x + 3)}{\lim_{x \to 4} (x - 2)}"),
        (r"Substitute \(x = 4\) into the numerator: \(4(4) + 3 = 19\).", r"\frac{16 + 3}{2} = \frac{19}{2}"),
    ],
    "lim-007": [
        (r"Plug in \(x = 2\) first: numerator \(8 - 8 = 0\) and denominator \(4 - 10 + 6 = 0\). That is the \(0/0\) indeterminate form, so we factor!", r"\lim_{x \to 2} \frac{x^3 - 2x^2}{x^2 - 5x + 6} \quad \left(\frac{0}{0}\text{ form}\right)"),
        (r"Factor \(x^2\) out of the numerator and split the quadratic denominator into two binomials.", r"\lim_{x \to 2} \frac{x^2(x - 2)}{(x - 2)(x - 3)}"),
        (r"Since \(x \to 2\) means \(x \ne 2\), cancel the common factor \((x - 2)\).", r"\lim_{x \to 2} \frac{x^2}{x - 3}"),
        (r"Now substitute \(x = 2\) safely into the simplified fraction.", r"\frac{2^2}{2 - 3} = \frac{4}{-1} = -4"),
    ],
    "lim-009": [
        (r"The absolute value \(|x - 3|\) equals \(-(x - 3)\) when \(x < 3\) and \(+(x - 3)\) when \(x > 3\).", r"\frac{|x - 3|}{x - 3} = \begin{cases} -1, & x < 3 \\ +1, & x > 3 \end{cases}"),
        (r"Find the left-hand limit (\(x < 3\)): the ratio simplifies to \(-1\).", r"\text{LHL} = \lim_{x \to 3^-} \frac{-(x - 3)}{x - 3} = -1"),
        (r"Find the right-hand limit (\(x > 3\)): the ratio simplifies to \(+1\).", r"\text{RHL} = \lim_{x \to 3^+} \frac{x - 3}{x - 3} = 1"),
        (r"Because \(-1 \ne 1\), the left and right limits disagree, so the two-sided limit does not exist.", r"\text{Does not exist}"),
    ],
    "lim-010": [
        (r"Rewrite \(32\) as \(2^5\) so the fraction matches the standard limit form.", r"\lim_{x \to 2} \frac{x^5 - 2^5}{x - 2}"),
        (r"Apply \(\lim_{x \to a} \frac{x^n - a^n}{x - a} = n a^{n-1}\) with \(n = 5\) and \(a = 2\).", r"5\cdot 2^{5-1} = 5\cdot 2^4"),
        (r"Compute \(2^4 = 16\) and multiply by \(5\).", r"5 \times 16 = 80"),
    ],
    "lim-011": [
        (r"Notice this matches the standard form \(\lim_{x \to 0} \frac{(1 + x)^n - 1}{x} = n\) directly with \(n = 5\).", r"\lim_{x \to 0} \frac{(1 + x)^5 - 1}{x}"),
        (r"You can also verify it by setting \(y = 1 + x\) (so as \(x \to 0,\ y \to 1\) and \(x = y - 1\)).", r"\lim_{y \to 1} \frac{y^5 - 1^5}{y - 1}"),
        (r"Apply \(n a^{n-1}\) with \(n = 5,\ a = 1\).", r"5\cdot 1^4 = 5"),
    ],
    "lim-012": [
        (r"Plugging in \(x = 1\) gives \(0/0\). Divide both numerator and denominator by \((x - 1)\) to expose two standard limits.", r"\lim_{x \to 1} \frac{\frac{x^{15} - 1^{15}}{x - 1}}{\frac{x^{10} - 1^{10}}{x - 1}}"),
        (r"Apply \(\lim_{x \to 1} \frac{x^k - 1}{x - 1} = k\) to both the top (\(k = 15\)) and the bottom (\(k = 10\)).", r"\frac{15}{10}"),
        (r"Reduce the fraction by dividing top and bottom by \(5\).", r"\frac{3}{2}"),
    ],
    "lim-013": [
        (r"Direct substitution gives \(0/0\). Rationalize the numerator by multiplying top and bottom by the conjugate \(\sqrt{1 + x} + 1\).", r"\lim_{x \to 0} \frac{(\sqrt{1 + x} - 1)(\sqrt{1 + x} + 1)}{x(\sqrt{1 + x} + 1)}"),
        (r"Use \((A - B)(A + B) = A^2 - B^2\) in the numerator: \((1 + x) - 1 = x\).", r"\lim_{x \to 0} \frac{x}{x(\sqrt{1 + x} + 1)}"),
        (r"Cancel \(x\) (since \(x \ne 0\) as \(x \to 0\)).", r"\lim_{x \to 0} \frac{1}{\sqrt{1 + x} + 1}"),
        (r"Now substitute \(x = 0\) safely.", r"\frac{1}{\sqrt{1} + 1} = \frac{1}{2}"),
    ],
    "lim-015": [
        (r"We have \(g(x)\) trapped (sandwiched) between two functions near \(x = 0\).", r"1 - x^2 \le g(x) \le 1 + x^2"),
        (r"Find the limit of the lower bounding function as \(x \to 0\).", r"\lim_{x \to 0} (1 - x^2) = 1 - 0 = 1"),
        (r"Find the limit of the upper bounding function as \(x \to 0\).", r"\lim_{x \to 0} (1 + x^2) = 1 + 0 = 1"),
        (r"Since both outer limits equal \(1\), the Squeeze (Sandwich) Theorem forces \(g(x)\) to approach \(1\) too.", r"\lim_{x \to 0} g(x) = 1"),
    ],
    "lim-016": [
        (r"Shift the variable so it approaches \(0\): let \(h = \frac{\pi}{2} - x\). As \(x \to \frac{\pi}{2}\), we have \(h \to 0\).", r"x = \frac{\pi}{2} - h"),
        (r"Use the co-function identity \(\cos\!\left(\frac{\pi}{2} - h\right) = \sin h\).", r"\lim_{h \to 0} \frac{\sin h}{h}"),
        (r"Apply the fundamental trigonometric limit \(\lim_{h \to 0} \frac{\sin h}{h} = 1\).", r"1"),
    ],
    "lim-017": [
        (r"To match the standard limit \(\lim_{u \to 0} \frac{\tan u}{u} = 1\), we need \(2x\) in the denominator too.", r"\lim_{x \to 0} \frac{\tan 2x}{2x}\cdot 2"),
        (r"Pull the constant \(2\) outside the limit.", r"2\lim_{x \to 0} \frac{\tan 2x}{2x}"),
        (r"Since \(2x \to 0\) as \(x \to 0\), the limit equals \(1\).", r"2\cdot 1 = 2"),
    ],
    "lim-018": [
        (r"Rewrite \(\csc x = \frac{1}{\sin x}\) and \(\cot x = \frac{\cos x}{\sin x}\) so they share a common denominator.", r"\lim_{x \to 0} \left(\frac{1}{\sin x} - \frac{\cos x}{\sin x}\right) = \lim_{x \to 0} \frac{1 - \cos x}{\sin x}"),
        (r"Divide both numerator and denominator by \(x\) to reveal two standard limits.", r"\lim_{x \to 0} \frac{\frac{1 - \cos x}{x}}{\frac{\sin x}{x}}"),
        (r"Recall \(\lim_{x \to 0} \frac{1 - \cos x}{x} = 0\) and \(\lim_{x \to 0} \frac{\sin x}{x} = 1\).", r"\frac{0}{1} = 0"),
    ],
    "lim-019": [
        (r"Factor \(\tan x\) out (or write \(\tan x = \frac{\sin x}{\cos x}\) and factor \(\sin x\)).", r"\tan x - \sin x = \sin x\left(\frac{1}{\cos x} - 1\right) = \frac{\sin x(1 - \cos x)}{\cos x}"),
        (r"Split \(\frac{1}{x^3}\) across the three factors so each matches a known limit.", r"\lim_{x \to 0} \left(\frac{\sin x}{x}\right)\cdot\left(\frac{1 - \cos x}{x^2}\right)\cdot\left(\frac{1}{\cos x}\right)"),
        (r"Evaluate each piece as \(x \to 0\): \(\frac{\sin x}{x} \to 1\), \(\frac{1 - \cos x}{x^2} \to \frac{1}{2}\), and \(\frac{1}{\cos 0} = 1\).", r"1 \cdot \frac{1}{2} \cdot 1 = \frac{1}{2}"),
    ],
    "lim-020": [
        (r"Check the denominator at \(x = 0\): \(1 + 0 = 1 \ne 0\). There is no indeterminate form!", r"\lim_{x \to 0} (1 + x) = 1 \ne 0"),
        (r"Evaluate numerator and denominator directly at \(x = 0\) (remember \(\cos 0 = 1\)).", r"\frac{\cos 0}{1 + 0} = \frac{1}{1}"),
        (r"Simplify.", r"1"),
    ],
    "lim-021": [
        (r"Split the fraction into two simpler terms over the common denominator \(2x\).", r"\lim_{x \to 0} \left(\frac{\sin 3x}{2x} + \frac{5x}{2x}\right)"),
        (r"Match the first term to \(\frac{\sin 3x}{3x}\) (giving \(\frac{3}{2}\)) and cancel \(x\) in the second term (giving \(\frac{5}{2}\)).", r"\frac{3}{2}\lim_{x \to 0}\frac{\sin 3x}{3x} + \frac{5}{2}"),
        (r"Since \(\lim_{x \to 0} \frac{\sin 3x}{3x} = 1\), add the two fractions.", r"\frac{3}{2} + \frac{5}{2} = \frac{8}{2} = 4"),
    ],
    "lim-022": [
        (r"Divide numerator and denominator by \(x\), then match each sine with its own angle.", r"\lim_{x \to 0} \frac{4\cdot\frac{\sin 4x}{4x}}{2\cdot\frac{\sin 2x}{2x}}"),
        (r"As \(x \to 0\), both \(\frac{\sin 4x}{4x} \to 1\) and \(\frac{\sin 2x}{2x} \to 1\).", r"\frac{4(1)}{2(1)} = \frac{4}{2}"),
        (r"Simplify to get the answer.", r"2"),
    ],
    "lim-023": [
        (r"Divide top and bottom by \(x\) and insert the matching constants \(3\) and \(1\).", r"\lim_{x \to 0} \frac{3\cdot\frac{\tan 3x}{3x}}{\frac{\sin x}{x}}"),
        (r"Apply \(\lim_{u \to 0} \frac{\tan u}{u} = 1\) on top and \(\lim_{x \to 0} \frac{\sin x}{x} = 1\) on bottom.", r"\frac{3\cdot 1}{1}"),
        (r"Simplify.", r"3"),
    ],
    "lim-024": [
        (r"Add and subtract \(1\) in the numerator to create two copies of the standard form \(\frac{1 - \cos kx}{x^2} \to \frac{k^2}{2}\).", r"\lim_{x \to 0} \frac{(1 - \cos 4x) - (1 - \cos 2x)}{x^2}"),
        (r"Split into two limits and apply \(\lim_{x \to 0} \frac{1 - \cos kx}{x^2} = \frac{k^2}{2}\).", r"\frac{4^2}{2} - \frac{2^2}{2} = \frac{16 - 4}{2}"),
        (r"Finish the arithmetic.", r"\frac{12}{2} = 6"),
    ],
    "lim-025": [
        (r"Use the half-angle identity \(1 - \cos 2\theta = 2\sin^2\theta\) with \(\theta = 3x\).", r"1 - \cos 6x = 2\sin^2(3x)"),
        (r"Substitute into the limit and rewrite so \((3x)^2 = 9x^2\) sits underneath \(\sin^2(3x)\).", r"\lim_{x \to 0} \frac{2\sin^2(3x)}{x^2} = 2\cdot 9\lim_{x \to 0}\left(\frac{\sin 3x}{3x}\right)^2"),
        (r"Since \(\frac{\sin 3x}{3x} \to 1\), multiply \(18 \cdot 1^2\).", r"18"),
    ],
    "lim-026": [
        (r"Apply the sum-to-product identity \(\sin C - \sin D = 2\cos\!\left(\frac{C+D}{2}\right)\sin\!\left(\frac{C-D}{2}\right)\) with \(C = 2x + 2h\) and \(D = 2x\).", r"\frac{C + D}{2} = 2x + h,\qquad \frac{C - D}{2} = h"),
        (r"Substitute into the difference quotient.", r"\lim_{h \to 0} \frac{2\cos(2x + h)\sin h}{h}"),
        (r"Group \(\frac{\sin h}{h}\) together and separate the remaining factor.", r"2\left(\lim_{h \to 0} \cos(2x + h)\right)\left(\lim_{h \to 0} \frac{\sin h}{h}\right)"),
        (r"Plug in \(h = 0\) into \(\cos(2x + h)\) and use \(\lim_{h \to 0} \frac{\sin h}{h} = 1\).", r"2\cos(2x)\cdot 1 = 2\cos 2x"),
    ],
    "lim-027": [
        (r"Write the first-principle (definition) formula for \(f(x) = \cos x\).", r"f'(x) = \lim_{h \to 0} \frac{\cos(x + h) - \cos x}{h}"),
        (r"Apply \(\cos C - \cos D = -2\sin\!\left(\frac{C+D}{2}\right)\sin\!\left(\frac{C-D}{2}\right)\) with \(C = x + h,\ D = x\).", r"\lim_{h \to 0} \frac{-2\sin\!\left(x + \frac{h}{2}\right)\sin\!\left(\frac{h}{2}\right)}{h}"),
        (r"Rewrite \(\frac{-2\sin(h/2)}{h} = -\frac{\sin(h/2)}{h/2}\) so it matches \(\lim_{u \to 0} \frac{\sin u}{u} = 1\).", r"-\left(\lim_{h \to 0} \sin\!\left(x + \frac{h}{2}\right)\right)\left(\lim_{h \to 0} \frac{\sin(h/2)}{h/2}\right)"),
        (r"Evaluate both limits as \(h \to 0\).", r"-\sin(x)\cdot 1 = -\sin x"),
    ],
    "lim-028": [
        (r"Rewrite \(\sin x - \cos x\) as a single sine using \(\frac{1}{\sqrt{2}} = \cos\frac{\pi}{4} = \sin\frac{\pi}{4}\).", r"\sin x - \cos x = \sqrt{2}\left(\sin x\cos\frac{\pi}{4} - \cos x\sin\frac{\pi}{4}\right) = \sqrt{2}\sin\!\left(x - \frac{\pi}{4}\right)"),
        (r"Substitute into the limit and pull \(\sqrt{2}\) outside.", r"\sqrt{2}\lim_{x \to \pi/4} \frac{\sin\!\left(x - \frac{\pi}{4}\right)}{x - \frac{\pi}{4}}"),
        (r"Set \(u = x - \frac{\pi}{4}\): as \(x \to \frac{\pi}{4}\), \(u \to 0\), so \(\frac{\sin u}{u} \to 1\).", r"\sqrt{2}\cdot 1 = \sqrt{2}"),
    ],
    "lim-029": [
        (r"Add and subtract \(1\) in the numerator to split it into two copies of the standard exponential limit.", r"\lim_{x \to 0} \frac{(e^x - 1) + (1 - e^{-x})}{x} = \lim_{x \to 0} \frac{e^x - 1}{x} + \lim_{x \to 0} \frac{e^{-x} - 1}{-x}"),
        (r"Notice \(\frac{1 - e^{-x}}{x} = \frac{e^{-x} - 1}{-x}\), which matches \(\lim_{u \to 0} \frac{e^u - 1}{u} = 1\) with \(u = -x\).", r"1 + 1"),
        (r"Add the two limits.", r"2"),
    ],
    "lim-030": [
        (r"Compare directly with the standard exponential limit \(\lim_{x \to 0} \frac{a^x - 1}{x} = \log a\).", r"a = 2"),
        (r"Remember why: by definition this limit equals the derivative of \(2^x\) at \(x = 0\), which is \(2^0\log 2 = \log 2\).", r"\lim_{x \to 0} \frac{2^x - 1}{x} = \log 2"),
        (r"Note that \(\log\) here always denotes the natural logarithm (\(\log_e\)).", r"\log 2"),
    ],
    "lim-031": [
        (r"Divide numerator and denominator by \(x\) to turn both pieces into standard limits.", r"\lim_{x \to 0} \frac{\frac{\log(1 + 2x)}{x}}{\frac{\sin x}{x}}"),
        (r"Multiply and divide the top by \(2\) so it matches \(\lim_{u \to 0} \frac{\log(1 + u)}{u} = 1\) with \(u = 2x\).", r"\frac{2\lim_{x \to 0}\frac{\log(1 + 2x)}{2x}}{\lim_{x \to 0}\frac{\sin x}{x}}"),
        (r"Both standard limits equal \(1\), so divide.", r"\frac{2(1)}{1} = 2"),
    ],
    "lim-032": [
        (r"To match \(\lim_{u \to 0} \frac{e^u - 1}{u} = 1\) with \(u = 3x\), multiply and divide by \(3\).", r"\lim_{x \to 0} \frac{e^{3x} - 1}{3x}\cdot 3"),
        (r"Pull out the constant \(3\).", r"3\lim_{x \to 0} \frac{e^{3x} - 1}{3x}"),
        (r"As \(x \to 0\), \(3x \to 0\), so the limit is \(1\).", r"3\cdot 1 = 3"),
    ],
    "lim-033": [
        (r"Add and subtract \(1\) in the numerator to separate \(5^x\) and \(3^x\).", r"\lim_{x \to 0} \frac{(5^x - 1) - (3^x - 1)}{x} = \lim_{x \to 0} \frac{5^x - 1}{x} - \lim_{x \to 0} \frac{3^x - 1}{x}"),
        (r"Apply \(\lim_{x \to 0} \frac{a^x - 1}{x} = \log a\) to both terms.", r"\log 5 - \log 3"),
        (r"Combine using the log quotient rule \(\log a - \log b = \log(a/b)\).", r"\log\frac{5}{3}"),
    ],
    "lim-034": [
        (r"Compute \(s(2)\) and \(s(2 + h)\) using \(s(t) = 4.9t^2\).", r"s(2) = 4.9(4) = 19.6,\qquad s(2 + h) = 4.9(4 + 4h + h^2) = 19.6 + 19.6h + 4.9h^2"),
        (r"Plug both into the average speed formula \(\frac{s(2 + h) - s(2)}{h}\).", r"\frac{(19.6 + 19.6h + 4.9h^2) - 19.6}{h} = \frac{19.6h + 4.9h^2}{h}"),
        (r"Factor out and cancel \(h\) (for \(h \ne 0\)) to get the average speed.", r"19.6 + 4.9h"),
        (r"Take the limit as \(h \to 0\) to get the instantaneous speed at \(t = 2\text{ s}\).", r"\lim_{h \to 0} (19.6 + 4.9h) = 19.6\text{ m/s}"),
    ],
    "lim-035": [
        (r"Write the definition of the derivative at \(a = 2\).", r"f'(2) = \lim_{h \to 0} \frac{f(2 + h) - f(2)}{h}"),
        (r"Substitute \(f(2 + h) = (2 + h)^2 = 4 + 4h + h^2\) and \(f(2) = 2^2 = 4\).", r"\lim_{h \to 0} \frac{(4 + 4h + h^2) - 4}{h} = \lim_{h \to 0} \frac{4h + h^2}{h}"),
        (r"Factor out \(h\) and cancel it with the denominator.", r"\lim_{h \to 0} (4 + h)"),
        (r"Substitute \(h = 0\) to finish.", r"f'(2) = 4"),
    ],
    "lim-036": [
        (r"Write the first-principle formula for \(f'(x)\).", r"f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}"),
        (r"Expand \(f(x + h) = (x + h)^2 + 3(x + h) = x^2 + 2xh + h^2 + 3x + 3h\) and subtract \(f(x) = x^2 + 3x\).", r"\lim_{h \to 0} \frac{2xh + h^2 + 3h}{h}"),
        (r"Factor out and cancel \(h\) from every term in the numerator.", r"\lim_{h \to 0} (2x + h + 3)"),
        (r"Set \(h = 0\) to get the derivative.", r"f'(x) = 2x + 3"),
    ],
    "lim-037": [
        (r"Find the \(y\)-coordinate of the point of tangency at \(x = 3\).", r"f(3) = 3^2 - 2(3) = 9 - 6 = 3 \implies (3, 3)"),
        (r"Differentiate \(f(x) = x^2 - 2x\) to find the slope formula.", r"f'(x) = 2x - 2"),
        (r"Evaluate the slope at \(x = 3\).", r"m = f'(3) = 2(3) - 2 = 4"),
        (r"Plug \((3, 3)\) and \(m = 4\) into point-slope form \(y - y_1 = m(x - x_1)\) and simplify.", r"y - 3 = 4(x - 3) \implies y = 4x - 12 + 3 \implies y = 4x - 9"),
    ],
    "lim-038": [
        (r"Instantaneous speed is the derivative of distance \(s(t)\) with respect to time \(t\).", r"v(t) = \frac{ds}{dt} = \frac{d}{dt}(4.9t^2)"),
        (r"Apply the power rule \(\frac{d}{dt}(t^2) = 2t\).", r"v(t) = 4.9\cdot 2t = 9.8t"),
        (r"Substitute \(t = 1\text{ s}\) to find the speed at that instant.", r"v(1) = 9.8(1) = 9.8\text{ m/s}"),
    ],
    "lim-039": [
        (r"Differentiate \(f(x) = x^4 + 2x\) term by term using the power rule.", r"f'(x) = 4x^3 + 2"),
        (r"Plug in \(x = 1\).", r"f'(1) = 4(1)^3 + 2 = 4 + 2"),
        (r"Add the numbers.", r"6"),
    ],
    "lim-040": [
        (r"Rewrite \(\frac{1}{x} = x^{-1}\) so you can apply the power rule.", r"f'(x) = \frac{d}{dx}(x^{-1}) = (-1)x^{-2} = -\frac{1}{x^2}"),
        (r"Plug in \(x = 3\).", r"f'(3) = -\frac{1}{3^2}"),
        (r"Square \(3\) to finish.", r"-\frac{1}{9}"),
    ],
    "lim-041": [
        (r"Rewrite \(\sqrt{x} = x^{1/2}\) and differentiate term by term.", r"f'(x) = 4\cdot\frac{d}{dx}(x^{1/2}) - \frac{d}{dx}(2)"),
        (r"Apply \(\frac{d}{dx}(\sqrt{x}) = \frac{1}{2\sqrt{x}}\); the derivative of the constant \(-2\) is \(0\).", r"4\cdot\frac{1}{2\sqrt{x}} - 0"),
        (r"Simplify \(\frac{4}{2} = 2\).", r"\frac{2}{\sqrt{x}}"),
    ],
    "lim-042": [
        (r"Apply the chain rule for linear powers: \(\frac{d}{dx}(ax + b)^n = na(ax + b)^{n-1}\) with \(a = 2,\ b = 3,\ n = 5\).", r"f'(x) = 5\cdot 2(2x + 3)^4 = 10(2x + 3)^4"),
        (r"Evaluate \(2x + 3\) at \(x = -1\): \(2(-1) + 3 = 1\).", r"f'(-1) = 10(1)^4"),
        (r"Since \(1^4 = 1\), finish.", r"10"),
    ],
    "lim-044": [
        (r"Differentiate every term separately using the sum/difference and constant-multiple rules.", r"\frac{d}{dx}(x^5) - 4\frac{d}{dx}(x^3) + 7\frac{d}{dx}(x) - \frac{d}{dx}(2)"),
        (r"Apply the power rule to each term (constant \(-2\) becomes \(0\)).", r"5x^4 - 4(3x^2) + 7(1) - 0"),
        (r"Multiply out \(4 \times 3 = 12\).", r"5x^4 - 12x^2 + 7"),
    ],
    "lim-045": [
        (r"Apply the product rule \((uv)' = u'v + uv'\) with \(u = x\) and \(v = \sin x\).", r"u' = 1,\qquad v' = \cos x"),
        (r"Substitute into \(u'v + uv'\).", r"(1)\sin x + x(\cos x)"),
        (r"Write cleanly.", r"\sin x + x\cos x"),
    ],
    "lim-046": [
        (r"Identify \(u = x + 1\) (numerator) and \(v = x^2 + 1\) (denominator), then find \(u'\) and \(v'\).", r"u' = 1,\qquad v' = 2x"),
        (r"Plug into the quotient rule \(\frac{u'v - uv'}{v^2}\).", r"\frac{1\cdot(x^2 + 1) - (x + 1)(2x)}{(x^2 + 1)^2}"),
        (r"Expand the numerator carefully (distribute the minus sign across \(2x^2 + 2x\)).", r"\frac{x^2 + 1 - 2x^2 - 2x}{(x^2 + 1)^2}"),
        (r"Combine like terms \(x^2 - 2x^2 = -x^2\).", r"\frac{1 - 2x - x^2}{(x^2 + 1)^2}"),
    ],
    "lim-047": [
        (r"Differentiate term by term: \((\sin x)' = \cos x\) and \((\cos x)' = -\sin x\).", r"f'(x) = \cos x - \sin x"),
        (r"Plug in \(x = \frac{\pi}{4}\), where \(\cos\frac{\pi}{4} = \sin\frac{\pi}{4} = \frac{1}{\sqrt{2}}\).", r"f'\!\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}"),
        (r"Subtract equal values.", r"0"),
    ],
    "lim-048": [
        (r"Differentiate term by term using constant-multiple rule.", r"5\frac{d}{dx}(\sin x) - 2\frac{d}{dx}(\cos x)"),
        (r"Substitute \((\sin x)' = \cos x\) and \((\cos x)' = -\sin x\).", r"5\cos x - 2(-\sin x)"),
        (r"Simplify the double negative (\(-(-2\sin x) = +2\sin x\)).", r"5\cos x + 2\sin x"),
    ],
    "lim-049": [
        (r"Use the product rule with \(u = x\) and \(v = \tan x\).", r"u' = 1,\qquad v' = \sec^2 x"),
        (r"Substitute into \(u'v + uv'\).", r"(1)\tan x + x\sec^2 x"),
        (r"Simplify.", r"\tan x + x\sec^2 x"),
    ],
    "lim-050": [
        (r"Differentiate each term separately using the standard trig derivative table.", r"\frac{d}{dx}(\tan x) + \frac{d}{dx}(\cot x)"),
        (r"Recall \((\tan x)' = \sec^2 x\) and \((\cot x)' = -\csc^2 x\).", r"\sec^2 x + (-\csc^2 x)"),
        (r"Write cleanly.", r"\sec^2 x - \csc^2 x"),
    ],
    "lim-051": [
        (r"Differentiate term by term: \((\sec x)' = \sec x\tan x\) and \((\tan x)' = \sec^2 x\).", r"y' = \sec x\tan x + \sec^2 x"),
        (r"Factor out the common factor \(\sec x\) from both terms.", r"\sec x(\tan x + \sec x)"),
        (r"Reorder inside the parentheses to match the original expression \(y\)! (Neat bonus: \(y' = y\sec x\).)", r"\sec x(\sec x + \tan x)"),
    ],
    "lim-052": [
        (r"Apply the sum and constant-multiple rules.", r"3\frac{d}{dx}(\cot x) + 5\frac{d}{dx}(\csc x)"),
        (r"Substitute \((\cot x)' = -\csc^2 x\) and \((\csc x)' = -\csc x\cot x\).", r"3(-\csc^2 x) + 5(-\csc x\cot x)"),
        (r"Simplify the signs.", r"-3\csc^2 x - 5\csc x\cot x"),
    ],
    "lim-053": [
        (r"Apply the chain rule (power rule first on \((\sin x)^2\), then multiply by \((\sin x)' = \cos x\)).", r"y' = 2\sin x\cdot\cos x"),
        (r"Recognize the double-angle identity \(2\sin x\cos x = \sin 2x\).", r"\sin 2x"),
        (r"Check: \(\sin^2 x = \frac{1 - \cos 2x}{2}\), whose derivative is \(\frac{2\sin 2x}{2} = \sin 2x\).", r"\sin 2x \quad \checkmark"),
    ],
    "lim-056": [
        (r"On the unit circle for \(0 < x < \frac{\pi}{2}\), compare areas: inner triangle \(<\) sector \(<\) outer right triangle.", r"\frac{1}{2}\sin x < \frac{1}{2}x < \frac{1}{2}\tan x"),
        (r"Multiply by \(2\) and divide by \(\sin x > 0\) to isolate \(\frac{x}{\sin x}\).", r"1 < \frac{x}{\sin x} < \frac{1}{\cos x}"),
        (r"Take reciprocals (which flips the inequalities). Because all terms are even functions, this also holds for \(-\frac{\pi}{2} < x < 0\).", r"\cos x < \frac{\sin x}{x} < 1"),
        (r"Take \(x \to 0\): \(\cos x \to 1\) and \(1 \to 1\), so by the Squeeze Theorem the middle ratio must tend to \(1\).", r"\lim_{x \to 0} \frac{\sin x}{x} = 1"),
    ],
    "lim-057": [
        (r"Recognize the limit \(\lim_{h \to 0} \frac{f(1 + h) - f(1)}{h}\) as the exact definition of \(f'(1)\).", r"\lim_{h \to 0} \frac{f(1 + h) - f(1)}{h} = f'(1)"),
        (r"Differentiate \(f(x) = x^2 - 1\) using the power rule.", r"f'(x) = 2x"),
        (r"Substitute \(x = 1\).", r"f'(1) = 2(1) = 2"),
    ],
    "lim-058": [
        (r"First check the right-hand limit (\(x \to a^+\)): set \(x = a + h\) with \(h \to 0^+\). Then \(-\frac{1}{h} \to -\infty\), so \(e^{-1/h} \to 0\).", r"\left|e^{-1/h}\cos\!\left(\frac{1}{h}\right)\right| \le e^{-1/h} \to 0 \implies \text{RHL} = 0"),
        (r"Next check the left-hand limit (\(x \to a^-\)): set \(x = a - h\) with \(h \to 0^+\). Then \(-\frac{1}{-h} = +\frac{1}{h} \to +\infty\), so \(e^{1/h} \to +\infty\)!", r"\text{LHL} = \lim_{h \to 0^+} e^{1/h}\cos\!\left(\frac{1}{h}\right)"),
        (r"As \(h \to 0^+\), \(\cos(1/h)\) oscillates between \(+1\) and \(-1\) while \(e^{1/h}\) blows up to \(+\infty\), so LHL oscillates unboundedly and does not exist.", r"\text{LHL does not exist}"),
        (r"Since LHL does not exist, the two-sided limit does not exist.", r"\text{Limit does not exist (RHL} = 0,\ \text{LHL does not exist)}"),
    ],
    "lim-059": [
        (r"Compute the area of the circular sector using \(A_{\text{sector}} = \frac{1}{2}r^2\theta\) with \(r = 2,\ \theta = \frac{\pi}{6}\).", r"A_{\text{sector}} = \frac{1}{2}(2^2)\left(\frac{\pi}{6}\right) = \frac{4\pi}{12} = \frac{\pi}{3}"),
        (r"Compute the area of the inscribed triangle using \(A_{\triangle} = \frac{1}{2}r^2\sin\theta\) (recall \(\sin\frac{\pi}{6} = \frac{1}{2}\)).", r"A_{\triangle} = \frac{1}{2}(2^2)\left(\frac{1}{2}\right) = 1"),
        (r"Subtract the triangle area from the sector area.", r"A_{\text{sector}} - A_{\triangle} = \frac{\pi}{3} - 1"),
    ],
    "lim-060": [
        (r"Let \(t = \pi - x\). As \(x \to \pi\), we have \(t \to 0\).", r"\lim_{t \to 0} \frac{\sin t}{\pi t}"),
        (r"Pull the constant \(\frac{1}{\pi}\) outside the limit.", r"\frac{1}{\pi}\lim_{t \to 0} \frac{\sin t}{t}"),
        (r"Apply the fundamental limit \(\lim_{t \to 0} \frac{\sin t}{t} = 1\).", r"\frac{1}{\pi}\cdot 1 = \frac{1}{\pi}"),
    ],
    "lim-061": [
        (r"Recall that \(\sin\!\left(\frac{1}{x}\right)\) is always bounded between \(-1\) and \(1\) for every \(x \ne 0\).", r"-1 \le \sin\!\left(\frac{1}{x}\right) \le 1"),
        (r"Multiply the entire inequality by \(x^2\) (since \(x^2 \ge 0\), the inequality signs do NOT flip).", r"-x^2 \le x^2\sin\!\left(\frac{1}{x}\right) \le x^2"),
        (r"Take \(x \to 0\) on both outer bounds: both \(-x^2 \to 0\) and \(x^2 \to 0\).", r"\lim_{x \to 0} (-x^2) = 0 = \lim_{x \to 0} x^2"),
        (r"By the Squeeze Theorem, the middle function must also approach \(0\).", r"\lim_{x \to 0} x^2\sin\!\left(\frac{1}{x}\right) = 0"),
    ],
    "lim-062": [
        (r"Direct substitution at \(x = 2\) gives \(\frac{8-8}{4-4} = \frac{0}{0}\), so factor both numerator and denominator.", r"x^3 - 8 = (x - 2)(x^2 + 2x + 4),\qquad x^2 - 4 = (x - 2)(x + 2)"),
        (r"Cancel the common factor \((x - 2)\) since \(x \ne 2\) as \(x \to 2\).", r"\lim_{x \to 2} \frac{x^2 + 2x + 4}{x + 2}"),
        (r"Now substitute \(x = 2\) into top and bottom.", r"\frac{2^2 + 2(2) + 4}{2 + 2} = \frac{4 + 4 + 4}{4} = \frac{12}{4}"),
        (r"Simplify the fraction.", r"3"),
    ],
    "lim-063": [
        (r"Direct substitution gives \(0/0\) and the denominator has a square root, so rationalize by multiplying top and bottom by \(\sqrt{x + 3} + 2\).", r"\lim_{x \to 1} \frac{(x^2 - 1)(\sqrt{x + 3} + 2)}{(x + 3) - 4}"),
        (r"Simplify the denominator \((x + 3) - 4 = x - 1\) and factor the numerator \(x^2 - 1 = (x - 1)(x + 1)\).", r"\lim_{x \to 1} \frac{(x - 1)(x + 1)(\sqrt{x + 3} + 2)}{x - 1}"),
        (r"Cancel \((x - 1)\) cleanly.", r"\lim_{x \to 1} (x + 1)(\sqrt{x + 3} + 2)"),
        (r"Substitute \(x = 1\) (noting \(\sqrt{4} = 2\)).", r"(1 + 1)(2 + 2) = 2 \times 4 = 8"),
    ],
    "lim-imp-001": [
        (r"Plugging in \(x = 0\) gives \(0/0\). Multiply top and bottom by the conjugate \(\sqrt{1 + x} + 1\).", r"\lim_{x \to 0} \frac{(1 + x) - 1}{x(\sqrt{1 + x} + 1)}"),
        (r"Simplify the numerator to \(x\) and cancel \(x\) with the denominator.", r"\lim_{x \to 0} \frac{1}{\sqrt{1 + x} + 1}"),
        (r"Plug in \(x = 0\) safely to finish.", r"\frac{1}{\sqrt{1} + 1} = \frac{1}{2}"),
    ],
    "lim-imp-002": [
        (r"Look at the denominator as \(x \to 1\): \(x^2 - 1 \to 0\).", r"\lim_{x \to 1} (x^2 - 1) = 0"),
        (r"For a fraction to have a FINITE limit (\(\pi\)) when its denominator goes to \(0\), the numerator MUST also go to \(0\)!", r"\lim_{x \to 1} \bigl[f(x) - 2\bigr] = \pi \cdot 0 = 0"),
        (r"Solve for \(\lim_{x \to 1} f(x)\) by adding \(2\) to both sides.", r"\lim_{x \to 1} f(x) = 2"),
    ],
    "lim-imp-003": [
        (r"Substitute \(u = x + 1\): as \(x \to 2\), we have \(u \to 3\), and notice \(x - 2 = (x + 1) - 3 = u - 3\).", r"\lim_{u \to 3} \frac{u^5 - 3^5}{u - 3}"),
        (r"Apply the standard formula \(\lim_{u \to a} \frac{u^n - a^n}{u - a} = n a^{n-1}\) with \(n = 5,\ a = 3\).", r"5\cdot 3^{5-1} = 5\cdot 3^4"),
        (r"Compute \(3^4 = 81\) and multiply by \(5\).", r"5 \times 81 = 405"),
    ],
    "lim-imp-004": [
        (r"Factor the denominator difference of squares: \(x^2 - 1 = (x - 1)(x + 1)\). Multiply top and bottom by \((x + 1)\) so the denominator matches the inside of \(\sin\).", r"\lim_{x \to 1} \frac{\sin(x^2 - 1)}{x^2 - 1}\cdot(x + 1)"),
        (r"As \(x \to 1\), \(g(x) = x^2 - 1 \to 0\), so \(\frac{\sin(x^2 - 1)}{x^2 - 1} \to 1\).", r"1 \cdot \lim_{x \to 1} (x + 1)"),
        (r"Substitute \(x = 1\) into \((x + 1)\).", r"1 \cdot (1 + 1) = 2"),
    ],
    "lim-imp-005": [
        (r"Apply the half-angle identity \(1 - \cos 2\theta = 2\sin^2\theta\) with \(\theta = 3x\).", r"1 - \cos 6x = 2\sin^2(3x)"),
        (r"Divide by \(x^2\) and multiply and divide by \(9\) so \((3x)^2 = 9x^2\) matches \(\sin^2(3x)\).", r"\lim_{x \to 0} \frac{2\sin^2(3x)}{x^2} = 18\lim_{x \to 0}\left(\frac{\sin 3x}{3x}\right)^2"),
        (r"Since \(\lim_{x \to 0} \frac{\sin 3x}{3x} = 1\) (matching the shortcut \(\frac{a^2}{2} = \frac{6^2}{2}\)), finish the product.", r"18 \cdot 1^2 = 18"),
    ],
    "lim-imp-006": [
        (r"Let \(t = \frac{\pi}{2} - x\), so \(x = \frac{\pi}{2} - t\) and as \(x \to \frac{\pi}{2}\), \(t \to 0\).", r"\lim_{t \to 0} \frac{\cos\!\left(\frac{\pi}{2} - t\right)}{t}"),
        (r"Use \(\cos\!\left(\frac{\pi}{2} - t\right) = \sin t\).", r"\lim_{t \to 0} \frac{\sin t}{t}"),
        (r"Apply the fundamental trigonometric limit.", r"1"),
    ],
    "lim-imp-007": [
        (r"Let \(t = \pi - x\), so \(x = \pi - t\) and as \(x \to \pi\), \(t \to 0\).", r"\lim_{t \to 0} \frac{\sin(\pi - t)}{t}"),
        (r"Use the allied-angle identity \(\sin(\pi - t) = \sin t\).", r"\lim_{t \to 0} \frac{\sin t}{t}"),
        (r"Evaluate the fundamental limit.", r"1"),
    ],
    "lim-imp-008": [
        (r"Add and subtract \(1\) in the numerator to separate the two exponentials.", r"\lim_{x \to 0} \frac{(e^{4x} - 1) - (e^{2x} - 1)}{x}"),
        (r"Split into two limits and apply \(\lim_{x \to 0} \frac{e^{kx} - 1}{x} = k\) to each.", r"\lim_{x \to 0}\frac{e^{4x} - 1}{x} - \lim_{x \to 0}\frac{e^{2x} - 1}{x} = 4 - 2"),
        (r"Subtract.", r"2"),
    ],
    "lim-imp-009": [
        (r"The derivative of \(y = e^x\) is \(y' = e^x\). Evaluate the slope at \(x = 0\).", r"m = e^0 = 1"),
        (r"Plug the point \((0, 1)\) and slope \(m = 1\) into point-slope form.", r"y - 1 = 1(x - 0) \implies y = 1 + x"),
        (r"Since the tangent stays very close to \(e^x\) near \(x = 0\), plug in \(x = 0.02\) to estimate \(e^{0.02}\).", r"e^{0.02} \approx 1 + 0.02 = 1.02"),
    ],
    "lim-imp-010": [
        (r"Factor \(e^3\) out of the numerator using \(e^{3+x} = e^3\cdot e^x\).", r"\lim_{x \to 0} \frac{e^3(e^x - 1)}{x}"),
        (r"Pull the constant \(e^3\) outside the limit.", r"e^3\lim_{x \to 0} \frac{e^x - 1}{x}"),
        (r"Apply \(\lim_{x \to 0} \frac{e^x - 1}{x} = 1\).", r"e^3\cdot 1 = e^3"),
    ],
    "lim-imp-011": [
        (r"A tangent parallel to the \(x\)-axis is horizontal, meaning its slope is \(f'(x) = 0\).", r"f'(x) = 3x^2 - 12x + 9 = 0"),
        (r"Divide by \(3\) and factor the quadratic.", r"x^2 - 4x + 3 = (x - 1)(x - 3) = 0 \implies x = 1,\ x = 3"),
        (r"Find the matching \(y\)-coordinates from the original function \(f(x) = x^3 - 6x^2 + 9x\).", r"f(1) = 1 - 6 + 9 = 4,\qquad f(3) = 27 - 54 + 27 = 0"),
        (r"Write both points cleanly.", r"(1, 4)\text{ and }(3, 0)"),
    ],
    "lim-imp-012": [
        (r"Parallel lines have the exact same slope. Read the slope \(m\) from \(y = 6x + 5\).", r"m = 6"),
        (r"Differentiate \(y = x^2\) and set the derivative equal to \(6\).", r"y' = 2x = 6 \implies x = 3"),
        (r"Find the corresponding \(y\)-coordinate on the curve \(y = x^2\).", r"y = 3^2 = 9 \implies (3, 9)"),
    ],
    "lim-imp-013": [
        (r"View the function as \(v^{-1}\) with \(v = ax^2 + bx + c\). Its derivative is \(v' = 2ax + b\).", r"\frac{d}{dx}(v^{-1}) = -v^{-2}\cdot v' = -\frac{v'}{v^2}"),
        (r"Substitute \(v\) and \(v'\) into the formula.", r"-\frac{2ax + b}{(ax^2 + bx + c)^2}"),
        (r"Double-check: using the quotient rule with \(u = 1,\ u' = 0\) gives the same \(\frac{0 - 1\cdot v'}{v^2} = -\frac{v'}{v^2}\).", r"-\frac{2ax + b}{(ax^2 + bx + c)^2} \quad \checkmark"),
    ],
    "lim-imp-014": [
        (r"Match \(\frac{x - 2}{x + 3}\) against \(\frac{ax + b}{cx + d}\).", r"a = 1,\quad b = -2,\quad c = 1,\quad d = 3"),
        (r"Compute the determinant \(ad - bc\) for the numerator.", r"ad - bc = (1)(3) - (-2)(1) = 3 + 2 = 5"),
        (r"Divide by the square of the denominator \((cx + d)^2\).", r"\frac{5}{(x + 3)^2}"),
    ],
    "lim-imp-015": [
        (r"Use Gauss's sum formula \(1 + 2 + \cdots + n = \frac{n(n + 1)}{2}\) with \(n = 100\).", r"\frac{100(100 + 1)}{2} = \frac{100 \times 101}{2}"),
        (r"Simplify \(\frac{100}{2} = 50\) and multiply by \(101\).", r"50 \times 101 = 5050"),
        (r"Bonus connection: if \(f(x) = 1 + x + x^2 + \cdots + x^{100}\), then \(f'(x) = 1 + 2x + \cdots + 100x^{99}\), so \(f'(1) = 5050\)!", r"5050"),
    ],
    "lim-imp-016": [
        (r"Apply the quotient rule with \(u = \sin x + \cos x\) and \(v = \sin x - \cos x\).", r"u' = \cos x - \sin x = -v,\qquad v' = \cos x + \sin x = u"),
        (r"Plug into \(\frac{u'v - uv'}{v^2}\) — notice how cleanly it collapses!", r"\frac{(-v)v - u(u)}{v^2} = -\frac{v^2 + u^2}{v^2}"),
        (r"Use the identity \((\sin x + \cos x)^2 + (\sin x - \cos x)^2 = 2(\sin^2 x + \cos^2 x) = 2\).", r"-\frac{2}{(\sin x - \cos x)^2}"),
    ],
    "lim-imp-017": [
        (r"Expand the numerator using \(\sin(x + a) = \sin x\cos a + \cos x\sin a\).", r"\frac{\sin x\cos a + \cos x\sin a}{\cos x} = \cos a\cdot\tan x + \sin a"),
        (r"Now differentiate with respect to \(x\) (remember \(\cos a\) and \(\sin a\) are constants!).", r"\cos a\cdot\frac{d}{dx}(\tan x) + \frac{d}{dx}(\sin a)"),
        (r"Substitute \((\tan x)' = \sec^2 x\) and \((\sin a)' = 0\).", r"\cos a\sec^2 x"),
    ],
    "lim-imp-018": [
        (r"Write in terms of sine and cosine: \(\csc x - \cot x = \frac{1 - \cos x}{\sin x}\).", r"\frac{1 - \cos x}{\sin x}"),
        (r"Apply half-angle identities \(1 - \cos x = 2\sin^2\frac{x}{2}\) and \(\sin x = 2\sin\frac{x}{2}\cos\frac{x}{2}\), then cancel \(2\sin\frac{x}{2}\).", r"\frac{2\sin^2(x/2)}{2\sin(x/2)\cos(x/2)} = \tan\frac{x}{2}"),
        (r"Take the limit as \(x \to 0\) (remember \(\tan 0 = 0\)).", r"\lim_{x \to 0} \tan\frac{x}{2} = 0"),
    ],
    "lim-imp-019": [
        (r"Multiply top and bottom by \(\cos x\) to eliminate \(\sec x\) before differentiating.", r"\frac{\sec x - 1}{\sec x + 1} = \frac{1 - \cos x}{1 + \cos x}"),
        (r"Apply the quotient rule with \(u = 1 - \cos x\ (u' = \sin x)\) and \(v = 1 + \cos x\ (v' = -\sin x)\).", r"\frac{\sin x(1 + \cos x) - (1 - \cos x)(-\sin x)}{(1 + \cos x)^2}"),
        (r"Expand the numerator: \(\sin x + \sin x\cos x + \sin x - \sin x\cos x = 2\sin x\)!", r"\frac{2\sin x}{(1 + \cos x)^2}"),
    ],
    "lim-imp-020": [
        (r"Use the left-hand limit definition with \(x = 0 - h = -h\) where \(h > 0\) approaches \(0\).", r"\text{LHL} = \lim_{h \to 0^+} \frac{|-h|}{-h}"),
        (r"Since \(h > 0\), \(|-h| = +h\).", r"\lim_{h \to 0^+} \frac{h}{-h}"),
        (r"Cancel \(h\) to get \(-1\).", r"-1"),
    ],
    "lim-imp-021": [
        (r"Use the right-hand limit definition with \(x = 0 + h = h\) where \(h > 0\) approaches \(0\).", r"\text{RHL} = \lim_{h \to 0^+} \frac{|h|}{h} = \lim_{h \to 0^+} \frac{h}{h} = 1"),
        (r"Compare with the left-hand limit from the previous card: \(\text{LHL} = -1\).", r"\text{LHL} = -1 \ne 1 = \text{RHL}"),
        (r"Because the two one-sided limits disagree, the two-sided limit does not exist.", r"\text{RHL} = 1\ (\text{two-sided limit does not exist})"),
    ],
    "lim-imp-022": [
        (r"Use the constant-multiple rule to pull \(5\) outside the limit.", r"5\lim_{x \to 0} \frac{\sin x}{x}"),
        (r"Apply the fundamental trigonometric limit \(\lim_{x \to 0} \frac{\sin x}{x} = 1\).", r"5 \cdot 1"),
        (r"Simplify.", r"5"),
    ],
    "lim-imp-023": [
        (r"For any polynomial \(P(x)\), evaluate the limit simply by substituting \(x = a\).", r"P(1) = 1^3 - 1^2 + 1"),
        (r"Compute \(1^3 = 1\) and \(1^2 = 1\).", r"1 - 1 + 1"),
        (r"Finish the arithmetic.", r"1"),
    ],
    "lim-imp-024": [
        (r"First confirm the denominator is nonzero at \(x = 3\): \(3 + 2 = 5 \ne 0\).", r"g(3) = 3 + 2 = 5 \ne 0"),
        (r"Substitute \(x = 3\) directly into the numerator: \(3^2 + 1 = 10\).", r"\frac{3^2 + 1}{3 + 2} = \frac{10}{5}"),
        (r"Divide.", r"2"),
    ],
    "lim-imp-025": [
        (r"Apply the product rule with \(u = (x + 1)^2\) and \(v = (x - 1)^3\) (using chain rule for each power).", r"y' = 2(x + 1)(x - 1)^3 + 3(x + 1)^2(x - 1)^2"),
        (r"Factor out the common powers \((x + 1)(x - 1)^2\) from both terms.", r"(x + 1)(x - 1)^2\bigl[2(x - 1) + 3(x + 1)\bigr]"),
        (r"Simplify inside the brackets: \(2x - 2 + 3x + 3 = 5x + 1\).", r"(x + 1)(x - 1)^2(5x + 1)"),
    ],
    "lim-imp-026": [
        (r"Differentiate the polynomial term by term using the power rule.", r"f'(x) = 0 + 2(1) + 3(2x) + 4(3x^2)"),
        (r"Multiply each coefficient cleanly.", r"f'(x) = 2 + 6x + 12x^2"),
        (r"Double-check: the constant \(1\) disappears, \(2x \to 2\), \(3x^2 \to 6x\), \(4x^3 \to 12x^2\).", r"f'(x) = 2 + 6x + 12x^2 \quad \checkmark"),
    ],
    "lim-imp-027": [
        (r"Use the chain rule on \((\sin x)^2\): bring down the \(2\), reduce the power to \(1\), and multiply by \((\sin x)' = \cos x\).", r"y' = 2\sin x\cos x"),
        (r"Collapse using the double-angle identity \(2\sin x\cos x = \sin 2x\).", r"\sin 2x"),
        (r"Verify: this is a single trig term with no products.", r"\sin 2x \quad \checkmark"),
    ],
    "lim-imp-028": [
        (r"Apply the product rule with \(u = \sin x,\ v = \cos x\).", r"y' = (\cos x)(\cos x) + (\sin x)(-\sin x) = \cos^2 x - \sin^2 x"),
        (r"Recognize the double-angle cosine identity \(\cos^2 x - \sin^2 x = \cos 2x\).", r"\cos 2x"),
        (r"Quick check: since \(\sin x\cos x = \frac{1}{2}\sin 2x\), differentiating gives \(\frac{1}{2}(2\cos 2x) = \cos 2x\).", r"\cos 2x \quad \checkmark"),
    ],
    "lim-imp-029": [
        (r"Factor \(x^4 - 1\) using the pattern \(x^n - 1 = (x - 1)(x^{n-1} + \cdots + 1)\) (or repeated difference of squares).", r"x^4 - 1 = (x - 1)(x^3 + x^2 + x + 1)"),
        (r"Cancel the common factor \((x - 1)\) (since \(x \ne 1\) as \(x \to 1\)).", r"\lim_{x \to 1} (x^3 + x^2 + x + 1)"),
        (r"Substitute \(x = 1\) into all four terms.", r"1 + 1 + 1 + 1 = 4"),
    ],
    "lim-imp-030": [
        (r"Factor both denominators so you can find their least common denominator (LCD).", r"x^2 - x = x(x - 1),\qquad x^3 - 3x^2 + 2x = x(x - 1)(x - 2)"),
        (r"Combine over the LCD \(x(x - 1)(x - 2)\) by multiplying the first fraction by \((x - 2)/(x - 2)\).", r"\frac{(x - 2)^2 - 1}{x(x - 1)(x - 2)} = \frac{x^2 - 4x + 3}{x(x - 1)(x - 2)}"),
        (r"Factor the numerator \(x^2 - 4x + 3 = (x - 1)(x - 3)\) and cancel \((x - 1)\).", r"\lim_{x \to 1} \frac{x - 3}{x(x - 2)}"),
        (r"Substitute \(x = 1\) safely.", r"\frac{1 - 3}{1(1 - 2)} = \frac{-2}{-1} = 2"),
    ],
    "lim-imp-031": [
        (r"Match directly to the standard rational-power limit \(\lim_{z \to 1} \frac{z^m - 1}{z^n - 1} = \frac{m}{n}\).", r"m = \frac{1}{3},\qquad n = \frac{1}{6}"),
        (r"Divide the exponents (or substitute \(t = z^{1/6}\) to get \(\lim_{t \to 1} \frac{t^2 - 1}{t - 1} = \lim_{t \to 1}(t + 1)\)).", r"\frac{1/3}{1/6} = \frac{6}{3}"),
        (r"Simplify.", r"2"),
    ],
    "lim-imp-032": [
        (r"Plugging in \(x = 3\) gives \(\frac{81 - 81}{18 - 15 - 3} = \frac{0}{0}\), so factor numerator and denominator.", r"x^4 - 81 = (x^2 - 9)(x^2 + 9) = (x - 3)(x + 3)(x^2 + 9)"),
        (r"Factor the quadratic denominator \(2x^2 - 5x - 3 = (x - 3)(2x + 1)\).", r"\lim_{x \to 3} \frac{(x - 3)(x + 3)(x^2 + 9)}{(x - 3)(2x + 1)}"),
        (r"Cancel \((x - 3)\) and plug in \(x = 3\).", r"\frac{(3 + 3)(3^2 + 9)}{2(3) + 1} = \frac{6 \times 18}{7}"),
        (r"Multiply \(6 \times 18 = 108\).", r"\frac{108}{7}"),
    ],
    "lim-imp-033": [
        (r"Multiply numerator and denominator by \(-1\) to write in standard \(1 - \cos\) form.", r"\lim_{x \to 0} \frac{1 - \cos 2x}{1 - \cos x}"),
        (r"Use \(1 - \cos 2\theta = 2\sin^2\theta\) on both top and bottom, and cancel \(2\).", r"\lim_{x \to 0} \frac{2\sin^2 x}{2\sin^2(x/2)} = \lim_{x \to 0} \frac{\sin^2 x}{\sin^2(x/2)}"),
        (r"Apply \(\sin x = 2\sin\frac{x}{2}\cos\frac{x}{2}\) so \(\sin^2 x = 4\sin^2\frac{x}{2}\cos^2\frac{x}{2}\), and cancel \(\sin^2\frac{x}{2}\).", r"\lim_{x \to 0} 4\cos^2\frac{x}{2}"),
        (r"Plug in \(x = 0\) (recall \(\cos 0 = 1\)).", r"4(1)^2 = 4"),
    ],
    "lim-imp-034": [
        (r"Shift the variable to \(0\): let \(h = x - \frac{\pi}{2}\), so \(x = \frac{\pi}{2} + h\) and \(2x = \pi + 2h\).", r"\lim_{h \to 0} \frac{\tan(\pi + 2h)}{h}"),
        (r"Since \(\tan\) has period \(\pi\), \(\tan(\pi + 2h) = \tan 2h\).", r"\lim_{h \to 0} \frac{\tan 2h}{h}"),
        (r"Match the denominator to \(2h\) by multiplying and dividing by \(2\).", r"2\lim_{h \to 0} \frac{\tan 2h}{2h} = 2\cdot 1 = 2"),
    ],
    "lim-imp-035": [
        (r"Factor \(x\) out of the numerator and keep \(\frac{x}{\sin x}\) grouped together.", r"\lim_{x \to 0} \frac{x(a + \cos x)}{b\sin x} = \frac{1}{b}\lim_{x \to 0}\frac{a + \cos x}{\frac{\sin x}{x}}"),
        (r"Evaluate each piece as \(x \to 0\): \(\cos 0 = 1\) and \(\frac{\sin x}{x} \to 1\).", r"\frac{1}{b}\cdot\frac{a + 1}{1}"),
        (r"Simplify (valid since \(b \ne 0\)).", r"\frac{a + 1}{b}"),
    ],
    "lim-imp-036": [
        (r"Divide both numerator and denominator by \(x\) (since \(x \ne 0\) as \(x \to 0\)).", r"\lim_{x \to 0} \frac{\frac{\sin ax}{x} + b}{a + \frac{\sin bx}{x}}"),
        (r"Insert matching constants \(a\) and \(b\) so both trig ratios become standard limits equal to \(1\).", r"\lim_{x \to 0} \frac{a\frac{\sin ax}{ax} + b}{a + b\frac{\sin bx}{bx}}"),
        (r"Take \(x \to 0\) and cancel \(a + b \ne 0\).", r"\frac{a + b}{a + b} = 1"),
    ],
    "lim-imp-037": [
        (r"Differentiate \(f(x) = 1 + x + x^2 + \cdots + x^{50}\) term by term using the power rule.", r"f'(x) = 1 + 2x + 3x^2 + \cdots + 50x^{49}"),
        (r"Plug in \(x = 1\) (every power of \(1\) equals \(1\)).", r"f'(1) = 1 + 2 + 3 + \cdots + 50"),
        (r"Apply Gauss's sum formula \(\frac{n(n + 1)}{2}\) with \(n = 50\).", r"\frac{50 \times 51}{2} = 25 \times 51 = 1275"),
    ],
    "lim-imp-038": [
        (r"Use the product rule with \(u = \csc x\) and \(v = \cot x\).", r"u' = -\csc x\cot x,\qquad v' = -\csc^2 x"),
        (r"Substitute into \(u'v + uv'\).", r"(-\csc x\cot x)(\cot x) + \csc x(-\csc^2 x)"),
        (r"Factor out the common term \(-\csc x\) from both terms.", r"-\csc x(\cot^2 x + \csc^2 x)"),
    ],
    "lim-imp-039": [
        (r"Identify numerator \(u = x + \cos x\) and denominator \(v = \tan x\), and differentiate each.", r"u' = 1 - \sin x,\qquad v' = \sec^2 x"),
        (r"Substitute into the quotient rule \(\frac{u'v - uv'}{v^2}\).", r"\frac{(1 - \sin x)\tan x - (x + \cos x)\sec^2 x}{\tan^2 x}"),
        (r"Verify every sign: first term is \(u'v\), minus second term \(uv'\), divided by \(v^2\).", r"\frac{(1 - \sin x)\tan x - (x + \cos x)\sec^2 x}{\tan^2 x}"),
    ],
    "lim-imp-040": [
        (r"Set \(u = x^5 - \cos x\) and \(v = \sin x\). Differentiate both: \(u' = 5x^4 + \sin x\) (watch \(-\cos x \to +\sin x\)) and \(v' = \cos x\).", r"y' = \frac{(5x^4 + \sin x)\sin x - (x^5 - \cos x)\cos x}{\sin^2 x}"),
        (r"Expand the numerator carefully.", r"5x^4\sin x + \sin^2 x - x^5\cos x + \cos^2 x"),
        (r"Use the Pythagorean identity \(\sin^2 x + \cos^2 x = 1\) to combine the two squared terms.", r"\frac{5x^4\sin x - x^5\cos x + 1}{\sin^2 x}"),
    ],
}
