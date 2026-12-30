# -*- coding: utf-8 -*-
"""Granular, single-operation worked step overrides keyed by (deck_id, card_id).

Expands all 139 terse cards (<= 2 steps) across Differentiability, Integrals,
Limits & Derivatives, and Vector Algebra into 3–6 crisp single-operation steps,
and splits 2 multi-implication steps in Differential Equations.

Rules enforced:
- Every string uses raw Python notation r"..." (no stray control characters).
- Inline math inside step reasons always uses \\( ... \\); no plain \\, _, ^ leaks.
- Equation strings are pure LaTeX (build_deck.py wraps them in \\[ ... \\]).
- Respects all user exclusions (no continuity/2nd-order in Differentiability;
  no partial fractions/cover-up in Integrals or Differential Equations).
"""

DETAILED_STEPS: dict[tuple[str, str], list[tuple[str, str]]] = {
    # =========================================================================
    # DIFFERENTIAL EQUATIONS (2 multi-operation steps split)
    # =========================================================================
    ("diffeq-ch9", "int-033"): [
        (
            r"Write the slope of the tangent as a first-order linear DE in standard form.",
            r"\frac{dy}{dx} - y = 2x",
        ),
        (
            r"Identify \(P = -1\) and \(Q = 2x\), then compute the integrating factor.",
            r"\text{I.F.} = e^{\int (-1)\,dx} = e^{-x}",
        ),
        (
            r"Multiply through by \(e^{-x}\) and integrate both sides (using \(\int xe^{-x}\,dx = -(x+1)e^{-x}\)).",
            r"y e^{-x} = 2\int x e^{-x}\,dx = -2(x + 1)e^{-x} + C",
        ),
        (
            r"Multiply both sides by \(e^x\) to get the general solution.",
            r"y = -2(x + 1) + Ce^{x}",
        ),
        (
            r"Substitute the origin \((0, 0)\) to form an equation for \(C\).",
            r"0 = -2(0 + 1) + Ce^{0} = -2 + C",
        ),
        (
            r"Solve for \(C\) and write the equation of the curve.",
            r"C = 2 \implies y = 2e^{x} - 2x - 2",
        ),
    ],
    ("diffeq-ch9", "hom-006"): [
        (
            r"Divide by \(x\) to rewrite the homogeneous DE in terms of \(\frac{y}{x}\).",
            r"\frac{dy}{dx} = \frac{y}{x} + e^{y/x}",
        ),
        (
            r"Substitute \(y = vx\) so that \(\frac{dy}{dx} = v + x\frac{dv}{dx}\).",
            r"v + x\frac{dv}{dx} = v + e^{v}",
        ),
        (
            r"Cancel \(v\) and separate the variables \(v\) and \(x\).",
            r"e^{-v}\,dv = \frac{dx}{x}",
        ),
        (
            r"Integrate both sides with respect to their variables.",
            r"-e^{-v} = \log|x| + C",
        ),
        (
            r"Substitute back \(v = \frac{y}{x}\) to obtain the general solution.",
            r"-e^{-y/x} = \log|x| + C",
        ),
        (
            r"Apply the condition \(y = 0\) at \(x = 1\) (since \(\log 1 = 0\) and \(e^0 = 1\)).",
            r"-1 = 0 + C \implies C = -1",
        ),
        (
            r"Substitute \(C = -1\) and multiply through by \(-1\).",
            r"e^{-y/x} = 1 - \log|x|",
        ),
    ],

    # =========================================================================
    # DIFFERENTIABILITY (17 terse cards -> 3–4 steps each)
    # =========================================================================
    ("differentiability-ch5", "diff-023"): [
        (
            r"Identify the inner function \(t = x^2 + 5\) and outer function \(y = \sin t\).",
            r"y = \sin t, \qquad t = x^2 + 5",
        ),
        (
            r"Differentiate the outer function with respect to \(t\).",
            r"\frac{dy}{dt} = \cos t",
        ),
        (
            r"Differentiate the inner function with respect to \(x\).",
            r"\frac{dt}{dx} = 2x",
        ),
        (
            r"Multiply using the chain rule and substitute \(t = x^2 + 5\) back.",
            r"\frac{dy}{dx} = (\cos t)(2x) = 2x\cos(x^2 + 5)",
        ),
    ],
    ("differentiability-ch5", "diff-026"): [
        (
            r"Identify the radicand \(f(x)\) inside the square root.",
            r"f(x) = 1 + \tan x",
        ),
        (
            r"Differentiate \(f(x)\) term by term using \(\frac{d}{dx}(\tan x) = \sec^2 x\).",
            r"f'(x) = 0 + \sec^2 x = \sec^2 x",
        ),
        (
            r"Substitute \(f(x)\) and \(f'(x)\) into \(\frac{d}{dx}\bigl(\sqrt{f(x)}\bigr) = \frac{f'(x)}{2\sqrt{f(x)}}\).",
            r"y' = \frac{\sec^2 x}{2\sqrt{1 + \tan x}}",
        ),
    ],
    ("differentiability-ch5", "diff-032"): [
        (
            r"Identify the inner function \(u = x^2\) so \(y = \sin^{-1} u\).",
            r"u = x^2 \implies u' = 2x",
        ),
        (
            r"Apply the chain rule with \(\frac{d}{du}(\sin^{-1} u) = \frac{1}{\sqrt{1 - u^2}}\).",
            r"y' = \frac{1}{\sqrt{1 - (x^2)^2}} \cdot \frac{d}{dx}(x^2)",
        ),
        (
            r"Simplify the power \((x^2)^2 = x^4\) and substitute \(\frac{d}{dx}(x^2) = 2x\).",
            r"y' = \frac{1}{\sqrt{1 - x^4}} \cdot 2x",
        ),
        (
            r"Combine into a single fraction.",
            r"y' = \frac{2x}{\sqrt{1 - x^4}}",
        ),
    ],
    ("differentiability-ch5", "diff-034"): [
        (
            r"Apply the chain rule with inner function \(u = x^2\).",
            r"y' = \frac{1}{1 + (x^2)^2} \cdot \frac{d}{dx}(x^2)",
        ),
        (
            r"Simplify \((x^2)^2 = x^4\) and substitute \(\frac{d}{dx}(x^2) = 2x\).",
            r"y' = \frac{2x}{1 + x^4}",
        ),
        (
            r"Substitute \(x = 1\) into the derivative expression.",
            r"y'(1) = \frac{2(1)}{1 + 1^4} = \frac{2}{2}",
        ),
        (
            r"Reduce the fraction to simplest form.",
            r"y'(1) = 1",
        ),
    ],
    ("differentiability-ch5", "diff-035"): [
        (
            r"Write the standard derivative formula for \(\cot^{-1} x\).",
            r"f'(x) = -\frac{1}{1 + x^2}",
        ),
        (
            r"Substitute \(x = 2\) into the denominator.",
            r"f'(2) = -\frac{1}{1 + 2^2}",
        ),
        (
            r"Evaluate the square and add to simplify.",
            r"f'(2) = -\frac{1}{1 + 4} = -\frac{1}{5}",
        ),
    ],
    ("differentiability-ch5", "diff-036"): [
        (
            r"Write the standard derivative formula for \(\sec^{-1} x\), keeping \(|x|\) positive.",
            r"f'(x) = \frac{1}{|x|\sqrt{x^2 - 1}}",
        ),
        (
            r"Substitute \(x = -2\) into both \(|x|\) and \(x^2 - 1\).",
            r"f'(-2) = \frac{1}{|-2|\sqrt{(-2)^2 - 1}}",
        ),
        (
            r"Simplify \(|-2| = 2\) and \(\sqrt{4 - 1} = \sqrt{3}\).",
            r"f'(-2) = \frac{1}{2\sqrt{3}}",
        ),
    ],
    ("differentiability-ch5", "diff-037"): [
        (
            r"Write the standard derivative formula for \(\csc^{-1} x\).",
            r"f'(x) = -\frac{1}{|x|\sqrt{x^2 - 1}}",
        ),
        (
            r"Substitute \(x = 2\) into both \(|x|\) and \(x^2 - 1\).",
            r"f'(2) = -\frac{1}{|2|\sqrt{2^2 - 1}}",
        ),
        (
            r"Simplify \(|2| = 2\) and \(\sqrt{4 - 1} = \sqrt{3}\).",
            r"f'(2) = -\frac{1}{2\sqrt{3}}",
        ),
    ],
    ("differentiability-ch5", "diff-048"): [
        (
            r"Label the two factors \(u = e^{-x}\) and \(v = \sin x\) and differentiate each.",
            r"u' = -e^{-x}, \qquad v' = \cos x",
        ),
        (
            r"Substitute into the product rule \(y' = u'v + uv'\).",
            r"y' = (-e^{-x})\sin x + e^{-x}\cos x",
        ),
        (
            r"Factor out the common term \(e^{-x}\) and write the positive term first.",
            r"y' = e^{-x}(\cos x - \sin x)",
        ),
    ],
    ("differentiability-ch5", "diff-049"): [
        (
            r"Apply \(\frac{d}{dx}(a^x) = a^x \log a\) with base \(a = 2\).",
            r"f'(x) = 2^x \log 2",
        ),
        (
            r"Substitute \(x = 3\) into the derivative.",
            r"f'(3) = 2^3 \log 2",
        ),
        (
            r"Evaluate \(2^3 = 8\).",
            r"f'(3) = 8\log 2",
        ),
    ],
    ("differentiability-ch5", "diff-050"): [
        (
            r"Apply the product rule with \(u = e^x\) and \(v = \log x\).",
            r"y' = \frac{d}{dx}(e^x)\cdot \log x + e^x \cdot \frac{d}{dx}(\log x)",
        ),
        (
            r"Insert \((e^x)' = e^x\) and \((\log x)' = \frac{1}{x}\).",
            r"y' = e^x \log x + \frac{e^x}{x} = e^x\!\left(\log x + \frac{1}{x}\right)",
        ),
        (
            r"Substitute \(x = 1\) into \(y'\).",
            r"y'(1) = e^1\!\left(\log 1 + \frac{1}{1}\right)",
        ),
        (
            r"Use \(\log 1 = 0\) to simplify.",
            r"y'(1) = e(0 + 1) = e",
        ),
    ],
    ("differentiability-ch5", "diff-051"): [
        (
            r"For \(x < 0\), rewrite \(|x| = -x\) so the argument of the logarithm is positive.",
            r"f(x) = \log(-x) \qquad (x < 0)",
        ),
        (
            r"Differentiate using the chain rule \(\frac{d}{dx}\bigl(\log g(x)\bigr) = \frac{g'(x)}{g(x)}\).",
            r"f'(x) = \frac{-1}{-x} = \frac{1}{x}",
        ),
        (
            r"Substitute \(x = -5\) into \(f'(x)\).",
            r"f'(-5) = \frac{1}{-5} = -\frac{1}{5}",
        ),
    ],
    ("differentiability-ch5", "diff-052"): [
        (
            r"Identify the exponent \(f(x) = \sin^{-1} x\) so \(y = e^{f(x)}\).",
            r"f(x) = \sin^{-1} x",
        ),
        (
            r"Differentiate the exponent \(f(x)\).",
            r"f'(x) = \frac{1}{\sqrt{1 - x^2}}",
        ),
        (
            r"Substitute into the composite exponential rule \(\frac{d}{dx}(e^{f(x)}) = e^{f(x)} f'(x)\).",
            r"y' = e^{\sin^{-1} x} \cdot \frac{1}{\sqrt{1 - x^2}} = \frac{e^{\sin^{-1} x}}{\sqrt{1 - x^2}}",
        ),
    ],
    ("differentiability-ch5", "diff-053"): [
        (
            r"Identify the inner argument \(f(x) = \sin x\) and compute its derivative.",
            r"f(x) = \sin x \implies f'(x) = \cos x",
        ),
        (
            r"Apply \(\frac{d}{dx}\bigl(\log f(x)\bigr) = \frac{f'(x)}{f(x)}\).",
            r"y' = \frac{\cos x}{\sin x}",
        ),
        (
            r"Rewrite the ratio \(\frac{\cos x}{\sin x}\) as a single trigonometric function.",
            r"y' = \cot x",
        ),
    ],
    ("differentiability-ch5", "diff-056"): [
        (
            r"Rewrite the logarithm using the power law \(\log(a^n) = n\log a\) (valid for \(x > 0\)).",
            r"y = \log(x^3) = 3\log x",
        ),
        (
            r"Factor out the constant \(3\) before differentiating.",
            r"y' = 3\frac{d}{dx}(\log x)",
        ),
        (
            r"Substitute \(\frac{d}{dx}(\log x) = \frac{1}{x}\) and simplify.",
            r"y' = 3 \cdot \frac{1}{x} = \frac{3}{x}",
        ),
    ],
    ("differentiability-ch5", "diff-057"): [
        (
            r"Convert base \(10\) to natural log using \(\log_b a = \frac{\log a}{\log b}\).",
            r"\log_{10} x = \frac{\log x}{\log 10}",
        ),
        (
            r"Pull out the constant factor \(\frac{1}{\log 10}\).",
            r"\frac{d}{dx}(\log_{10} x) = \frac{1}{\log 10}\cdot \frac{d}{dx}(\log x)",
        ),
        (
            r"Apply \(\frac{d}{dx}(\log x) = \frac{1}{x}\) and combine denominators.",
            r"\frac{d}{dx}(\log_{10} x) = \frac{1}{x\log 10}",
        ),
    ],
    ("differentiability-ch5", "diff-059"): [
        (
            r"Recall the logarithmic derivative result for \(f(x) = x^x\) (with \(x > 0\)).",
            r"f'(x) = x^x(1 + \log x)",
        ),
        (
            r"Substitute \(x = e\) into the derivative formula.",
            r"f'(e) = e^e(1 + \log e)",
        ),
        (
            r"Use the identity \(\log e = 1\) and add inside the bracket.",
            r"f'(e) = e^e(1 + 1) = 2e^e",
        ),
    ],
    ("differentiability-ch5", "diff-072"): [
        (
            r"Compare \(\frac{1 + x}{1 - x}\) with \(\frac{a + b}{1 - ab}\); here \(a = 1\) and \(b = x\), with \(ab = x < 1\).",
            r"y = \tan^{-1}\!\left(\frac{1 + x}{1 - 1\cdot x}\right) = \tan^{-1} 1 + \tan^{-1} x",
        ),
        (
            r"Evaluate the constant principal value \(\tan^{-1} 1 = \frac{\pi}{4}\).",
            r"y = \frac{\pi}{4} + \tan^{-1} x",
        ),
        (
            r"Differentiate each term with respect to \(x\) (constant derivative is \(0\)).",
            r"\frac{dy}{dx} = 0 + \frac{1}{1 + x^2} = \frac{1}{1 + x^2}",
        ),
    ],

    # =========================================================================
    # INTEGRALS (49 terse cards -> 3–5 steps each)
    # =========================================================================
    ("integrals-ch7", "int-001"): [
        (
            r"Start from the given antiderivative identity.",
            r"\int f(x)\,dx = x^3 + C",
        ),
        (
            r"Differentiate both sides with respect to \(x\) (using \(\frac{d}{dx}\int f(x)\,dx = f(x)\)).",
            r"f(x) = \frac{d}{dx}(x^3 + C)",
        ),
        (
            r"Apply the power rule to \(x^3\) and note that \(\frac{d}{dx}(C) = 0\).",
            r"f(x) = 3x^2 + 0 = 3x^2",
        ),
    ],
    ("integrals-ch7", "int-003"): [
        (
            r"Apply linearity to split the integral and pull out constant coefficients.",
            r"3\int x^2\,dx + 2\int x\,dx + \int 1\,dx",
        ),
        (
            r"Integrate each term separately using the power rule.",
            r"3\left(\frac{x^3}{3}\right) + 2\left(\frac{x^2}{2}\right) + x + C",
        ),
        (
            r"Cancel the matching factors of \(3\) and \(2\) to simplify.",
            r"x^3 + x^2 + x + C",
        ),
    ],
    ("integrals-ch7", "int-005"): [
        (
            r"Identify the exponent \(n = 5\) (confirm \(n \ne -1\)).",
            r"\int x^5\,dx",
        ),
        (
            r"Substitute \(n = 5\) into the power rule \(\int x^n\,dx = \frac{x^{n+1}}{n+1} + C\).",
            r"\frac{x^{5 + 1}}{5 + 1} + C",
        ),
        (
            r"Evaluate \(5 + 1 = 6\) in both exponent and denominator.",
            r"\frac{x^6}{6} + C",
        ),
    ],
    ("integrals-ch7", "int-006"): [
        (
            r"Expand the binomial square \((x + 1)^2\) in the numerator.",
            r"\int \frac{x^2 + 2x + 1}{x}\,dx",
        ),
        (
            r"Divide each term of the numerator by \(x\).",
            r"\int \left(x + 2 + \frac{1}{x}\right)dx",
        ),
        (
            r"Integrate each term using the power rule and \(\int \frac{1}{x}\,dx = \log|x|\).",
            r"\frac{x^2}{2} + 2x + \log|x| + C",
        ),
    ],
    ("integrals-ch7", "int-007"): [
        (
            r"Split the fraction over the common denominator \(e^x\).",
            r"\int \left(\frac{e^{2x}}{e^x} - \frac{1}{e^x}\right)dx",
        ),
        (
            r"Simplify each exponential ratio using laws of exponents.",
            r"\int \left(e^x - e^{-x}\right)dx",
        ),
        (
            r"Integrate term by term using \(\int e^x\,dx = e^x\) and \(\int e^{-x}\,dx = -e^{-x}\).",
            r"e^x - (-e^{-x}) + C = e^x + e^{-x} + C",
        ),
    ],
    ("integrals-ch7", "int-008"): [
        (
            r"Recall the standard exponential integral \(\int a^x\,dx = \frac{a^x}{\log a} + C\) (\(a > 0, a \ne 1\)).",
            r"\int a^x\,dx = \frac{a^x}{\log a} + C",
        ),
        (
            r"Match the base \(a = 2\) to the given integrand \(2^x\).",
            r"\int 2^x\,dx = \frac{2^x}{\log 2} + C",
        ),
        (
            r"Verify quickly by differentiating: \(\frac{d}{dx}\bigl(\frac{2^x}{\log 2}\bigr) = \frac{2^x \log 2}{\log 2} = 2^x\).",
            r"\text{Antiderivative} = \frac{2^x}{\log 2} + C",
        ),
    ],
    ("integrals-ch7", "int-009"): [
        (
            r"Write the standard antiderivative of \(\sin x\) inside evaluation brackets.",
            r"\bigl[-\cos x\bigr]_0^\pi",
        ),
        (
            r"Substitute the upper limit \(x = \pi\) and lower limit \(x = 0\).",
            r"(-\cos\pi) - (-\cos 0)",
        ),
        (
            r"Insert the exact values \(\cos\pi = -1\) and \(\cos 0 = 1\).",
            r"-(-1) - (-1) = 1 + 1",
        ),
        (
            r"Add to get the final definite value.",
            r"2",
        ),
    ],
    ("integrals-ch7", "int-010"): [
        (
            r"Split the sum into two separate standard integrals.",
            r"\int \sin x\,dx + \int \cos x\,dx",
        ),
        (
            r"Integrate each trigonometric term separately.",
            r"(-\cos x) + \sin x + C",
        ),
        (
            r"Reorder to put the positive term first.",
            r"\sin x - \cos x + C",
        ),
    ],
    ("integrals-ch7", "int-011"): [
        (
            r"Replace the integral with the antiderivative \(\tan x\) in evaluation brackets.",
            r"\bigl[\tan x\bigr]_0^{\pi/4}",
        ),
        (
            r"Substitute the upper limit \(x = \frac{\pi}{4}\) and lower limit \(x = 0\).",
            r"\tan\frac{\pi}{4} - \tan 0",
        ),
        (
            r"Insert exact values \(\tan\frac{\pi}{4} = 1\) and \(\tan 0 = 0\).",
            r"1 - 0 = 1",
        ),
    ],
    ("integrals-ch7", "int-012"): [
        (
            r"Split the fraction into two separate ratios.",
            r"\int \left(\frac{\cos^2 x}{\sin^2 x \cos^2 x} - \frac{\sin^2 x}{\sin^2 x \cos^2 x}\right)dx",
        ),
        (
            r"Cancel common factors and rewrite as reciprocal-squared trig functions.",
            r"\int \left(\frac{1}{\sin^2 x} - \frac{1}{\cos^2 x}\right)dx = \int (\csc^2 x - \sec^2 x)\,dx",
        ),
        (
            r"Integrate each standard term (\(\int \csc^2 x\,dx = -\cot x\) and \(\int \sec^2 x\,dx = \tan x\)).",
            r"-\cot x - \tan x + C",
        ),
    ],
    ("integrals-ch7", "int-013"): [
        (
            r"Distribute \(\sec x\) across both terms inside the parentheses.",
            r"\int (\sec^2 x - \sec x \tan x)\,dx",
        ),
        (
            r"Split into two standard trigonometric integrals.",
            r"\int \sec^2 x\,dx - \int \sec x \tan x\,dx",
        ),
        (
            r"Evaluate each standard integral and add one constant \(C\).",
            r"\tan x - \sec x + C",
        ),
    ],
    ("integrals-ch7", "int-014"): [
        (
            r"Split each squared denominator into a product of two identical trig factors.",
            r"\int \left(\frac{1}{\cos x}\cdot\frac{\sin x}{\cos x} + \frac{1}{\sin x}\cdot\frac{\cos x}{\sin x}\right)dx",
        ),
        (
            r"Rewrite using reciprocal and quotient identities.",
            r"\int (\sec x \tan x + \csc x \cot x)\,dx",
        ),
        (
            r"Integrate both standard forms and add \(C\).",
            r"\sec x - \csc x + C",
        ),
    ],
    ("integrals-ch7", "int-015"): [
        (
            r"Apply the standard inverse-sine antiderivative with limits \(0\) to \(1\).",
            r"\bigl[\sin^{-1} x\bigr]_0^1",
        ),
        (
            r"Substitute the upper and lower limits.",
            r"\sin^{-1}(1) - \sin^{-1}(0)",
        ),
        (
            r"Insert principal values \(\sin^{-1}(1) = \frac{\pi}{2}\) and \(\sin^{-1}(0) = 0\).",
            r"\frac{\pi}{2} - 0 = \frac{\pi}{2}",
        ),
    ],
    ("integrals-ch7", "int-016"): [
        (
            r"Apply the standard inverse-tangent antiderivative with limits \(0\) to \(1\).",
            r"\bigl[\tan^{-1} x\bigr]_0^1",
        ),
        (
            r"Substitute the upper and lower limits.",
            r"\tan^{-1}(1) - \tan^{-1}(0)",
        ),
        (
            r"Insert principal values \(\tan^{-1}(1) = \frac{\pi}{4}\) and \(\tan^{-1}(0) = 0\).",
            r"\frac{\pi}{4} - 0 = \frac{\pi}{4}",
        ),
    ],
    ("integrals-ch7", "int-017"): [
        (
            r"Apply the standard inverse-secant antiderivative between \(\sqrt{2}\) and \(2\).",
            r"\bigl[\sec^{-1} x\bigr]_{\sqrt{2}}^2",
        ),
        (
            r"Substitute the upper and lower limits.",
            r"\sec^{-1}(2) - \sec^{-1}(\sqrt{2})",
        ),
        (
            r"Insert exact values \(\sec^{-1}(2) = \frac{\pi}{3}\) and \(\sec^{-1}(\sqrt{2}) = \frac{\pi}{4}\).",
            r"\frac{\pi}{3} - \frac{\pi}{4}",
        ),
        (
            r"Combine over the common denominator \(12\).",
            r"\frac{4\pi - 3\pi}{12} = \frac{\pi}{12}",
        ),
    ],
    ("integrals-ch7", "int-019"): [
        (
            r"Differentiate the denominator \(f(x) = x^2 + 2x + 5\) to compare with the numerator.",
            r"f'(x) = 2x + 2 = 2(x + 1)",
        ),
        (
            r"Multiply and divide by \(2\) so the numerator equals \(f'(x)\).",
            r"\frac{1}{2}\int \frac{2x + 2}{x^2 + 2x + 5}\,dx",
        ),
        (
            r"Apply \(\int \frac{f'(x)}{f(x)}\,dx = \log|f(x)| + C\) (since \(x^2 + 2x + 5 = (x+1)^2 + 4 > 0\), drop the absolute value).",
            r"\frac{1}{2}\log(x^2 + 2x + 5) + C",
        ),
    ],
    ("integrals-ch7", "int-020"): [
        (
            r"Choose the substitution \(t = \log x\) and differentiate to find \(dt\).",
            r"t = \log x \implies dt = \frac{1}{x}\,dx",
        ),
        (
            r"Rewrite the entire integral in terms of \(t\).",
            r"\int t^2\,dt",
        ),
        (
            r"Apply the power rule for integration.",
            r"\frac{t^3}{3} + C",
        ),
        (
            r"Substitute back \(t = \log x\).",
            r"\frac{(\log x)^3}{3} + C",
        ),
    ],
    ("integrals-ch7", "int-021"): [
        (
            r"Let \(u = 3x + 2\), so \(du = 3\,dx\) and \(dx = \frac{1}{3}\,du\).",
            r"\int \cos(3x + 2)\,dx = \frac{1}{3}\int \cos u\,du",
        ),
        (
            r"Integrate \(\cos u\) using \(\int \cos u\,du = \sin u + C\).",
            r"\frac{1}{3}\sin u + C",
        ),
        (
            r"Substitute back \(u = 3x + 2\).",
            r"\frac{1}{3}\sin(3x + 2) + C",
        ),
    ],
    ("integrals-ch7", "int-022"): [
        (
            r"Write the standard antiderivative \(\int \tan x\,dx = \log|\sec x|\) with limits.",
            r"\bigl[\log|\sec x|\bigr]_0^{\pi/4}",
        ),
        (
            r"Substitute the upper limit \(\sec\frac{\pi}{4} = \sqrt{2}\) and lower limit \(\sec 0 = 1\).",
            r"\log\sqrt{2} - \log 1",
        ),
        (
            r"Use \(\log 1 = 0\) and \(\log\sqrt{2} = \log(2^{1/2}) = \frac{1}{2}\log 2\).",
            r"\frac{1}{2}\log 2",
        ),
    ],
    ("integrals-ch7", "int-023"): [
        (
            r"Write the standard antiderivative \(\int \cot x\,dx = \log|\sin x|\) with limits.",
            r"\bigl[\log|\sin x|\bigr]_{\pi/6}^{\pi/2}",
        ),
        (
            r"Substitute the upper and lower limits (\(\sin\frac{\pi}{2} = 1\), \(\sin\frac{\pi}{6} = \frac{1}{2}\)).",
            r"\log 1 - \log\!\left(\frac{1}{2}\right)",
        ),
        (
            r"Use \(\log 1 = 0\) and \(-\log\frac{1}{2} = \log 2\).",
            r"0 - (-\log 2) = \log 2",
        ),
    ],
    ("integrals-ch7", "int-024"): [
        (
            r"Write the standard antiderivative \(\int \sec x\,dx = \log|\sec x + \tan x|\) with limits.",
            r"\bigl[\log|\sec x + \tan x|\bigr]_0^{\pi/4}",
        ),
        (
            r"Evaluate at \(x = \frac{\pi}{4}\) (\(\sec\frac{\pi}{4} = \sqrt{2}, \tan\frac{\pi}{4} = 1\)) and \(x = 0\) (\(\sec 0 = 1, \tan 0 = 0\)).",
            r"\log(\sqrt{2} + 1) - \log(1 + 0)",
        ),
        (
            r"Simplify using \(\log 1 = 0\).",
            r"\log(\sqrt{2} + 1)",
        ),
    ],
    ("integrals-ch7", "int-025"): [
        (
            r"Write the standard antiderivative \(\int \csc x\,dx = \log|\csc x - \cot x|\) with limits.",
            r"\bigl[\log|\csc x - \cot x|\bigr]_{\pi/6}^{\pi/4}",
        ),
        (
            r"Evaluate at \(x = \frac{\pi}{4}\) (\(\csc = \sqrt{2}, \cot = 1\)) and \(x = \frac{\pi}{6}\) (\(\csc = 2, \cot = \sqrt{3}\)).",
            r"\log(\sqrt{2} - 1) - \log(2 - \sqrt{3})",
        ),
        (
            r"Combine the two logarithms using \(\log A - \log B = \log\!\left(\frac{A}{B}\right)\).",
            r"\log\!\left(\frac{\sqrt{2} - 1}{2 - \sqrt{3}}\right)",
        ),
    ],
    ("integrals-ch7", "int-026"): [
        (
            r"Replace \(\sin^2 x\) with the power-reduction identity \(\frac{1 - \cos 2x}{2}\).",
            r"\int \frac{1 - \cos 2x}{2}\,dx",
        ),
        (
            r"Pull out the constant \(\frac{1}{2}\) and split into two integrals.",
            r"\frac{1}{2}\left(\int 1\,dx - \int \cos 2x\,dx\right)",
        ),
        (
            r"Integrate each term (using \(\int \cos 2x\,dx = \frac{\sin 2x}{2}\)).",
            r"\frac{1}{2}\left(x - \frac{\sin 2x}{2}\right) + C",
        ),
        (
            r"Distribute \(\frac{1}{2}\) across both terms.",
            r"\frac{x}{2} - \frac{\sin 2x}{4} + C",
        ),
    ],
    ("integrals-ch7", "int-027"): [
        (
            r"Replace \(\cos^2 x\) with the power-reduction identity \(\frac{1 + \cos 2x}{2}\).",
            r"\int \frac{1 + \cos 2x}{2}\,dx",
        ),
        (
            r"Pull out the constant \(\frac{1}{2}\) and split into two integrals.",
            r"\frac{1}{2}\left(\int 1\,dx + \int \cos 2x\,dx\right)",
        ),
        (
            r"Integrate each term (using \(\int \cos 2x\,dx = \frac{\sin 2x}{2}\)).",
            r"\frac{1}{2}\left(x + \frac{\sin 2x}{2}\right) + C",
        ),
        (
            r"Distribute \(\frac{1}{2}\) across both terms.",
            r"\frac{x}{2} + \frac{\sin 2x}{4} + C",
        ),
    ],
    ("integrals-ch7", "int-028"): [
        (
            r"Rewrite the integrand using the Pythagorean identity \(\tan^2 x = \sec^2 x - 1\).",
            r"\int_0^{\pi/4} (\sec^2 x - 1)\,dx",
        ),
        (
            r"Integrate term by term.",
            r"\bigl[\tan x - x\bigr]_0^{\pi/4}",
        ),
        (
            r"Evaluate at the upper limit \(x = \frac{\pi}{4}\) and lower limit \(x = 0\).",
            r"\left(\tan\frac{\pi}{4} - \frac{\pi}{4}\right) - (\tan 0 - 0)",
        ),
        (
            r"Insert \(\tan\frac{\pi}{4} = 1\) and \(\tan 0 = 0\) to simplify.",
            r"1 - \frac{\pi}{4}",
        ),
    ],
    ("integrals-ch7", "int-030"): [
        (
            r"Rewrite \(\cos^3 x\) using the triple-angle identity \(\cos^3 x = \frac{3\cos x + \cos 3x}{4}\).",
            r"\int \frac{3\cos x + \cos 3x}{4}\,dx",
        ),
        (
            r"Pull out \(\frac{1}{4}\) and split into two standard cosine integrals.",
            r"\frac{1}{4}\left(3\int \cos x\,dx + \int \cos 3x\,dx\right)",
        ),
        (
            r"Integrate each term (\(\int \cos 3x\,dx = \frac{\sin 3x}{3}\)).",
            r"\frac{1}{4}\left(3\sin x + \frac{\sin 3x}{3}\right) + C",
        ),
        (
            r"Distribute \(\frac{1}{4}\) to get the final form.",
            r"\frac{3}{4}\sin x + \frac{1}{12}\sin 3x + C",
        ),
    ],
    ("integrals-ch7", "int-031"): [
        (
            r"Multiply and divide by \(2\) to match \(2\sin A\cos B\).",
            r"\frac{1}{2}\int 2\sin 2x \cos 3x\,dx",
        ),
        (
            r"Apply \(2\sin A\cos B = \sin(A + B) + \sin(A - B)\) with \(A = 2x, B = 3x\) (note \(\sin(-x) = -\sin x\)).",
            r"\frac{1}{2}\int \bigl(\sin 5x + \sin(-x)\bigr)\,dx = \frac{1}{2}\int (\sin 5x - \sin x)\,dx",
        ),
        (
            r"Integrate each sine term separately.",
            r"\frac{1}{2}\left(-\frac{\cos 5x}{5} - (-\cos x)\right) + C",
        ),
        (
            r"Distribute \(\frac{1}{2}\) and simplify signs.",
            r"-\frac{\cos 5x}{10} + \frac{\cos x}{2} + C",
        ),
    ],
    ("integrals-ch7", "int-032"): [
        (
            r"Multiply and divide by \(2\) to match \(2\cos A\cos B\).",
            r"\frac{1}{2}\int 2\cos 4x \cos 2x\,dx",
        ),
        (
            r"Apply \(2\cos A\cos B = \cos(A + B) + \cos(A - B)\) with \(A = 4x, B = 2x\).",
            r"\frac{1}{2}\int (\cos 6x + \cos 2x)\,dx",
        ),
        (
            r"Integrate each cosine term separately.",
            r"\frac{1}{2}\left(\frac{\sin 6x}{6} + \frac{\sin 2x}{2}\right) + C",
        ),
        (
            r"Distribute \(\frac{1}{2}\) across both terms.",
            r"\frac{\sin 6x}{12} + \frac{\sin 2x}{4} + C",
        ),
    ],
    ("integrals-ch7", "int-033"): [
        (
            r"Multiply and divide by \(2\) and put the larger angle first (\(A = 4x, B = 3x\)).",
            r"\frac{1}{2}\int 2\sin 4x \sin 3x\,dx",
        ),
        (
            r"Apply \(2\sin A\sin B = \cos(A - B) - \cos(A + B)\).",
            r"\frac{1}{2}\int (\cos x - \cos 7x)\,dx",
        ),
        (
            r"Integrate each cosine term separately.",
            r"\frac{1}{2}\left(\sin x - \frac{\sin 7x}{7}\right) + C",
        ),
        (
            r"Distribute \(\frac{1}{2}\) across both terms.",
            r"\frac{\sin x}{2} - \frac{\sin 7x}{14} + C",
        ),
    ],
    ("integrals-ch7", "int-034"): [
        (
            r"Rewrite the denominator using \(\sin x + \cos x = \sqrt{2}\sin\!\left(x + \frac{\pi}{4}\right)\).",
            r"\int \frac{dx}{\sqrt{2}\sin\!\left(x + \frac{\pi}{4}\right)}",
        ),
        (
            r"Pull out \(\frac{1}{\sqrt{2}}\) and rewrite \(\frac{1}{\sin u} = \csc u\).",
            r"\frac{1}{\sqrt{2}}\int \csc\!\left(x + \frac{\pi}{4}\right)dx",
        ),
        (
            r"Apply the alternate standard form \(\int \csc u\,du = \log\left|\tan\frac{u}{2}\right| + C\) with \(u = x + \frac{\pi}{4}\).",
            r"\frac{1}{\sqrt{2}}\log\left|\tan\!\left(\frac{x + \frac{\pi}{4}}{2}\right)\right| + C",
        ),
        (
            r"Divide the angle inside \(\tan\) by \(2\).",
            r"\frac{1}{\sqrt{2}}\log\left|\tan\!\left(\frac{x}{2} + \frac{\pi}{8}\right)\right| + C",
        ),
    ],
    ("integrals-ch7", "int-036"): [
        (
            r"Rewrite \(9 = 3^2\) to match the form \(\frac{1}{x^2 - a^2}\) with \(a = 3\).",
            r"\int_4^5 \frac{dx}{x^2 - 3^2}",
        ),
        (
            r"Apply \(\int \frac{dx}{x^2 - a^2} = \frac{1}{2a}\log\left|\frac{x - a}{x + a}\right|\) with \(a = 3\).",
            r"\frac{1}{6}\left[\log\left|\frac{x - 3}{x + 3}\right|\right]_4^5",
        ),
        (
            r"Substitute the upper limit \(x = 5\) and lower limit \(x = 4\).",
            r"\frac{1}{6}\left(\log\frac{2}{8} - \log\frac{1}{7}\right)",
        ),
        (
            r"Combine the logs using \(\log A - \log B = \log(A/B)\) and simplify \(\frac{2}{8} \cdot 7 = \frac{7}{4}\).",
            r"\frac{1}{6}\log\!\left(\frac{1}{4}\cdot 7\right) = \frac{1}{6}\log\frac{7}{4}",
        ),
    ],
    ("integrals-ch7", "int-037"): [
        (
            r"Factor out \(-1\) from the \(x\)-terms to prepare for completing the square.",
            r"5 - 8x - x^2 = 5 - (x^2 + 8x)",
        ),
        (
            r"Add and subtract \(4^2 = 16\) inside the bracket to form a perfect square.",
            r"5 - \bigl[(x + 4)^2 - 16\bigr] = 21 - (x + 4)^2 = (\sqrt{21})^2 - (x + 4)^2",
        ),
        (
            r"Apply \(\int \frac{du}{a^2 - u^2} = \frac{1}{2a}\log\left|\frac{a + u}{a - u}\right| + C\) with \(u = x + 4, a = \sqrt{21}\).",
            r"\frac{1}{2\sqrt{21}}\log\left|\frac{\sqrt{21} + (x + 4)}{\sqrt{21} - (x + 4)}\right| + C",
        ),
        (
            r"Remove the inner parentheses cleanly.",
            r"\frac{1}{2\sqrt{21}}\log\left|\frac{\sqrt{21} + x + 4}{\sqrt{21} - x - 4}\right| + C",
        ),
    ],
    ("integrals-ch7", "int-038"): [
        (
            r"Complete the square in the denominator using \(\frac{-6}{2} = -3\).",
            r"x^2 - 6x + 13 = (x^2 - 6x + 9) + 4 = (x - 3)^2 + 2^2",
        ),
        (
            r"Rewrite the integral with \(u = x - 3\) (\(du = dx\)) and \(a = 2\).",
            r"\int \frac{du}{u^2 + 2^2}",
        ),
        (
            r"Apply \(\int \frac{du}{u^2 + a^2} = \frac{1}{a}\tan^{-1}\!\left(\frac{u}{a}\right) + C\) and substitute back \(u = x - 3\).",
            r"\frac{1}{2}\tan^{-1}\!\left(\frac{x - 3}{2}\right) + C",
        ),
    ],
    ("integrals-ch7", "int-040"): [
        (
            r"Factor out \(-1\) from the \(x\)-terms inside the square root.",
            r"5 - 4x - x^2 = 5 - (x^2 + 4x)",
        ),
        (
            r"Complete the square by adding and subtracting \(2^2 = 4\) inside the bracket.",
            r"5 - \bigl[(x + 2)^2 - 4\bigr] = 9 - (x + 2)^2 = 3^2 - (x + 2)^2",
        ),
        (
            r"Substitute \(u = x + 2\) (\(du = dx\)) and \(a = 3\) into \(\int \frac{du}{\sqrt{a^2 - u^2}} = \sin^{-1}\!\left(\frac{u}{a}\right) + C\).",
            r"\sin^{-1}\!\left(\frac{x + 2}{3}\right) + C",
        ),
    ],
    ("integrals-ch7", "int-045"): [
        (
            r"Identify the first function inside the bracket as \(f(x)\).",
            r"f(x) = \tan x",
        ),
        (
            r"Differentiate \(f(x)\) to verify the second term equals \(f'(x)\).",
            r"f'(x) = \sec^2 x",
        ),
        (
            r"Apply the cancellation identity \(\int e^x\bigl[f(x) + f'(x)\bigr]\,dx = e^x f(x) + C\).",
            r"e^x\tan x + C",
        ),
    ],
    ("integrals-ch7", "int-049"): [
        (
            r"Apply the standard antiderivative \(\int xe^x\,dx = e^x(x - 1)\) with limits \(0\) to \(1\).",
            r"\bigl[e^x(x - 1)\bigr]_0^1",
        ),
        (
            r"Substitute the upper limit \(x = 1\) and lower limit \(x = 0\).",
            r"e^1(1 - 1) - e^0(0 - 1)",
        ),
        (
            r"Simplify using \(e^0 = 1\).",
            r"e(0) - 1(-1) = 0 + 1 = 1",
        ),
    ],
    ("integrals-ch7", "int-050"): [
        (
            r"Apply the standard antiderivative \(\int \log x\,dx = x\log x - x\) with limits \(1\) to \(e\).",
            r"\bigl[x\log x - x\bigr]_1^e",
        ),
        (
            r"Substitute the upper limit \(x = e\) and lower limit \(x = 1\).",
            r"(e\log e - e) - (1\log 1 - 1)",
        ),
        (
            r"Insert the exact values \(\log e = 1\) and \(\log 1 = 0\).",
            r"(e - e) - (0 - 1) = 0 - (-1) = 1",
        ),
    ],
    ("integrals-ch7", "int-051"): [
        (
            r"Match \(e^x\sin x\) to \(e^{ax}\sin bx\) and read off \(a\) and \(b\).",
            r"a = 1, \qquad b = 1",
        ),
        (
            r"Compute the denominator constant \(a^2 + b^2\).",
            r"a^2 + b^2 = 1^2 + 1^2 = 2",
        ),
        (
            r"Substitute \(a, b\) into \(\frac{e^{ax}}{a^2 + b^2}(a\sin bx - b\cos bx) + C\).",
            r"\frac{e^x}{2}(\sin x - \cos x) + C",
        ),
    ],
    ("integrals-ch7", "int-052"): [
        (
            r"Match \(e^{2x}\cos 3x\) to \(e^{ax}\cos bx\) and read off \(a\) and \(b\).",
            r"a = 2, \qquad b = 3",
        ),
        (
            r"Compute the denominator constant \(a^2 + b^2\).",
            r"a^2 + b^2 = 2^2 + 3^2 = 4 + 9 = 13",
        ),
        (
            r"Substitute \(a, b\) into \(\frac{e^{ax}}{a^2 + b^2}(a\cos bx + b\sin bx) + C\).",
            r"\frac{e^{2x}}{13}(2\cos 3x + 3\sin 3x) + C",
        ),
    ],
    ("integrals-ch7", "int-053"): [
        (
            r"Apply the standard antiderivative \(\int \sin^{-1} x\,dx = x\sin^{-1} x + \sqrt{1 - x^2}\) with limits.",
            r"\left[x\sin^{-1} x + \sqrt{1 - x^2}\right]_0^1",
        ),
        (
            r"Substitute the upper limit \(x = 1\) and lower limit \(x = 0\).",
            r"\bigl(1\cdot\sin^{-1}(1) + \sqrt{1 - 1}\bigr) - \bigl(0\cdot\sin^{-1}(0) + \sqrt{1 - 0}\bigr)",
        ),
        (
            r"Insert \(\sin^{-1}(1) = \frac{\pi}{2}\) and simplify both brackets.",
            r"\left(\frac{\pi}{2} + 0\right) - (0 + 1) = \frac{\pi}{2} - 1",
        ),
    ],
    ("integrals-ch7", "int-054"): [
        (
            r"Apply the standard antiderivative \(\int \tan^{-1} x\,dx = x\tan^{-1} x - \frac{1}{2}\log(1 + x^2)\) with limits.",
            r"\left[x\tan^{-1} x - \frac{1}{2}\log(1 + x^2)\right]_0^1",
        ),
        (
            r"Substitute the upper limit \(x = 1\) and lower limit \(x = 0\).",
            r"\left(1\cdot\tan^{-1}(1) - \frac{1}{2}\log(1 + 1)\right) - \left(0 - \frac{1}{2}\log 1\right)",
        ),
        (
            r"Insert \(\tan^{-1}(1) = \frac{\pi}{4}\) and \(\log 1 = 0\) to simplify.",
            r"\frac{\pi}{4} - \frac{1}{2}\log 2",
        ),
    ],
    ("integrals-ch7", "int-055"): [
        (
            r"Identify the integrand \(f(t) = t^2\) inside the definite integral with upper limit \(x\).",
            r"f(t) = t^2",
        ),
        (
            r"Apply FTC 1: replace \(t\) with the upper limit \(x\).",
            r"\frac{d}{dx}\int_0^x t^2\,dt = x^2",
        ),
        (
            r"Evaluate the resulting function at \(x = 3\).",
            r"3^2 = 9",
        ),
    ],
    ("integrals-ch7", "int-056"): [
        (
            r"Find an antiderivative \(F(x)\) of \(f(x) = x^2\).",
            r"F(x) = \frac{x^3}{3}",
        ),
        (
            r"Substitute into FTC 2: \(F(1) - F(0)\).",
            r"F(1) - F(0) = \frac{1^3}{3} - \frac{0^3}{3}",
        ),
        (
            r"Evaluate the powers and subtract.",
            r"\frac{1}{3} - 0 = \frac{1}{3}",
        ),
    ],
    ("integrals-ch7", "int-060"): [
        (
            r"Factor the constant \(2\) outside the integral sign.",
            r"\int_4^1 2f(x)\,dx = 2\int_4^1 f(x)\,dx",
        ),
        (
            r"Swap the upper and lower limits using P1 (which introduces a minus sign).",
            r"2\int_4^1 f(x)\,dx = -2\int_1^4 f(x)\,dx",
        ),
        (
            r"Substitute the given value \(\int_1^4 f(x)\,dx = 7\) and multiply.",
            r"-2(7) = -14",
        ),
    ],
    ("integrals-ch7", "int-064"): [
        (
            r"Apply Property P4 with \(a = 1\): replace every \(x\) by \(1 - x\).",
            r"I = \int_0^1 (1 - x)\bigl(1 - (1 - x)\bigr)^5\,dx = \int_0^1 (1 - x)x^5\,dx",
        ),
        (
            r"Distribute \(x^5\) across the binomial.",
            r"I = \int_0^1 (x^5 - x^6)\,dx",
        ),
        (
            r"Integrate term by term and evaluate between \(0\) and \(1\).",
            r"I = \left[\frac{x^6}{6} - \frac{x^7}{7}\right]_0^1 = \frac{1}{6} - \frac{1}{7}",
        ),
        (
            r"Combine over the common denominator \(42\).",
            r"I = \frac{7 - 6}{42} = \frac{1}{42}",
        ),
    ],
    ("integrals-ch7", "int-065"): [
        (
            r"Set \(2a = \pi\) (so \(a = \frac{\pi}{2}\)) and check \(f(\pi - x)\).",
            r"f(\pi - x) = \sin^2(\pi - x) = (\sin x)^2 = f(x)",
        ),
        (
            r"By P5, since \(f(2a - x) = f(x)\), double the integral over the half-interval \(\left[0, \frac{\pi}{2}\right]\).",
            r"\int_0^\pi \sin^2 x\,dx = 2\int_0^{\pi/2} \sin^2 x\,dx",
        ),
        (
            r"Insert the standard value \(\int_0^{\pi/2} \sin^2 x\,dx = \frac{\pi}{4}\) and multiply.",
            r"2 \cdot \frac{\pi}{4} = \frac{\pi}{2}",
        ),
    ],
    ("integrals-ch7", "int-066"): [
        (
            r"First check P5 on \([0, 2\pi]\) with \(a = \pi\): \(\cos(2\pi - x) = \cos x\).",
            r"f(2\pi - x) = \cos^5(2\pi - x) = \cos^5 x = f(x)",
        ),
        (
            r"Apply P5 to halve the interval to \([0, \pi]\).",
            r"I = 2\int_0^\pi \cos^5 x\,dx",
        ),
        (
            r"Check P5 again on \([0, \pi]\) with \(a = \frac{\pi}{2}\): \(\cos(\pi - x) = -\cos x\).",
            r"f(\pi - x) = \cos^5(\pi - x) = -\cos^5 x = -f(x)",
        ),
        (
            r"Since the integrand is antisymmetric about \(\frac{\pi}{2}\), the integral equals \(0\).",
            r"I = 2 \cdot 0 = 0",
        ),
    ],
    ("integrals-ch7", "int-067"): [
        (
            r"Split the integral over the symmetric interval \([-1, 1]\) into two terms.",
            r"\int_{-1}^1 x^5\,dx + \int_{-1}^1 x^2\,dx",
        ),
        (
            r"Note \(x^5\) is odd (\((-x)^5 = -x^5\)), so its integral vanishes by P6.",
            r"\int_{-1}^1 x^5\,dx = 0",
        ),
        (
            r"Note \(x^2\) is even (\((-x)^2 = x^2\)), so double its integral over \([0, 1]\).",
            r"\int_{-1}^1 x^2\,dx = 2\int_0^1 x^2\,dx",
        ),
        (
            r"Integrate and evaluate at the limits.",
            r"2\left[\frac{x^3}{3}\right]_0^1 = 2\left(\frac{1}{3} - 0\right) = \frac{2}{3}",
        ),
    ],
    ("integrals-ch7", "int-071"): [
        (
            r"Apply P4 on \(\left[0, \frac{\pi}{2}\right]\) by replacing \(x\) with \(\frac{\pi}{2} - x\).",
            r"I = \int_0^{\pi/2} \frac{\sin^4(\frac{\pi}{2} - x)}{\sin^4(\frac{\pi}{2} - x) + \cos^4(\frac{\pi}{2} - x)}\,dx = \int_0^{\pi/2} \frac{\cos^4 x}{\cos^4 x + \sin^4 x}\,dx",
        ),
        (
            r"Add the original and transformed integrals (same denominator).",
            r"2I = \int_0^{\pi/2} \frac{\sin^4 x + \cos^4 x}{\sin^4 x + \cos^4 x}\,dx = \int_0^{\pi/2} 1\,dx",
        ),
        (
            r"Evaluate the unit integral and divide by \(2\).",
            r"2I = \frac{\pi}{2} \implies I = \frac{\pi}{4}",
        ),
    ],

    # =========================================================================
    # LIMITS & DERIVATIVES (40 terse cards -> 3–4 steps each)
    # =========================================================================
    ("limits-derivatives-ch12", "lim-002"): [
        (
            r"Apply the sum and difference rule to split the limit across each term.",
            r"\lim_{x \to 1} x^3 - \lim_{x \to 1} x^2 + \lim_{x \to 1} 1",
        ),
        (
            r"Substitute \(x = 1\) into each individual limit.",
            r"(1)^3 - (1)^2 + 1",
        ),
        (
            r"Simplify the arithmetic.",
            r"1 - 1 + 1 = 1",
        ),
    ],
    ("limits-derivatives-ch12", "lim-003"): [
        (
            r"Apply the product rule to split the limit into two factors.",
            r"\left(\lim_{x \to 2}(x^2 + 1)\right)\left(\lim_{x \to 2}(3x - 2)\right)",
        ),
        (
            r"Substitute \(x = 2\) into each polynomial factor.",
            r"(2^2 + 1)\bigl(3(2) - 2\bigr)",
        ),
        (
            r"Evaluate each bracket and multiply.",
            r"(4 + 1)(6 - 2) = 5 \cdot 4 = 20",
        ),
    ],
    ("limits-derivatives-ch12", "lim-005"): [
        (
            r"Check the denominator limit first to ensure it is non-zero.",
            r"\lim_{x \to 4} (x - 2) = 4 - 2 = 2 \ne 0",
        ),
        (
            r"Apply the quotient rule to separate numerator and denominator limits.",
            r"\frac{\lim_{x \to 4} (4x + 3)}{\lim_{x \to 4} (x - 2)}",
        ),
        (
            r"Substitute \(x = 4\) and simplify the fraction.",
            r"\frac{4(4) + 3}{4 - 2} = \frac{16 + 3}{2} = \frac{19}{2}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-010"): [
        (
            r"Rewrite the constant \(32\) as a power of \(2\) to match the numerator structure.",
            r"\lim_{x \to 2} \frac{x^5 - 2^5}{x - 2}",
        ),
        (
            r"Apply \(\lim_{x \to a} \frac{x^n - a^n}{x - a} = na^{n-1}\) with \(n = 5\) and \(a = 2\).",
            r"5 \cdot (2)^{5 - 1} = 5 \cdot 2^4",
        ),
        (
            r"Evaluate \(2^4 = 16\) and multiply by \(5\).",
            r"5 \cdot 16 = 80",
        ),
    ],
    ("limits-derivatives-ch12", "lim-011"): [
        (
            r"Substitute \(y = x + 1\), noting that \(x = y - 1\) and \(y \to 1\) as \(x \to 0\).",
            r"\lim_{y \to 1} \frac{y^5 - 1}{y - 1}",
        ),
        (
            r"Rewrite \(1 = 1^5\) and apply the standard power limit with \(n = 5, a = 1\).",
            r"5(1)^{5 - 1} = 5(1)^4",
        ),
        (
            r"Simplify to obtain the limit value.",
            r"5",
        ),
    ],
    ("limits-derivatives-ch12", "lim-012"): [
        (
            r"Divide both numerator and denominator by \((x - 1)\) to create two standard limits.",
            r"\frac{\lim_{x \to 1}\frac{x^{15} - 1^{15}}{x - 1}}{\lim_{x \to 1}\frac{x^{10} - 1^{10}}{x - 1}}",
        ),
        (
            r"Apply \(\lim_{x \to 1}\frac{x^n - 1^n}{x - 1} = n(1)^{n-1}\) to numerator and denominator.",
            r"\frac{15(1)^{14}}{10(1)^9} = \frac{15}{10}",
        ),
        (
            r"Reduce the fraction by dividing top and bottom by \(5\).",
            r"\frac{3}{2}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-013"): [
        (
            r"Rationalise the numerator by multiplying top and bottom by the conjugate \(\sqrt{1 + x} + 1\).",
            r"\lim_{x \to 0} \frac{(\sqrt{1 + x} - 1)(\sqrt{1 + x} + 1)}{x(\sqrt{1 + x} + 1)}",
        ),
        (
            r"Apply \((a - b)(a + b) = a^2 - b^2\) in the numerator.",
            r"\lim_{x \to 0} \frac{(1 + x) - 1}{x(\sqrt{1 + x} + 1)} = \lim_{x \to 0} \frac{x}{x(\sqrt{1 + x} + 1)}",
        ),
        (
            r"Cancel the common factor \(x\) (since \(x \ne 0\) near \(0\)).",
            r"\lim_{x \to 0} \frac{1}{\sqrt{1 + x} + 1}",
        ),
        (
            r"Substitute \(x = 0\) and simplify.",
            r"\frac{1}{\sqrt{1 + 0} + 1} = \frac{1}{2}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-016"): [
        (
            r"Introduce \(h = \frac{\pi}{2} - x\); as \(x \to \frac{\pi}{2}\), we have \(h \to 0\) and \(x = \frac{\pi}{2} - h\).",
            r"\lim_{h \to 0} \frac{\cos\!\left(\frac{\pi}{2} - h\right)}{h}",
        ),
        (
            r"Use the co-function identity \(\cos\!\left(\frac{\pi}{2} - h\right) = \sin h\).",
            r"\lim_{h \to 0} \frac{\sin h}{h}",
        ),
        (
            r"Apply the fundamental sine limit.",
            r"1",
        ),
    ],
    ("limits-derivatives-ch12", "lim-017"): [
        (
            r"Multiply and divide by \(2\) so the denominator matches the angle \(2x\).",
            r"\lim_{x \to 0} \left(2 \cdot \frac{\tan 2x}{2x}\right)",
        ),
        (
            r"Factor out the constant \(2\) and put \(u = 2x \to 0\).",
            r"2\lim_{u \to 0} \frac{\tan u}{u}",
        ),
        (
            r"Apply \(\lim_{u \to 0} \frac{\tan u}{u} = 1\).",
            r"2 \cdot 1 = 2",
        ),
    ],
    ("limits-derivatives-ch12", "lim-018"): [
        (
            r"Rewrite \(\csc x = \frac{1}{\sin x}\) and \(\cot x = \frac{\cos x}{\sin x}\) over a common denominator.",
            r"\lim_{x \to 0} \frac{1 - \cos x}{\sin x}",
        ),
        (
            r"Divide both numerator and denominator by \(x\).",
            r"\frac{\lim_{x \to 0}\frac{1 - \cos x}{x}}{\lim_{x \to 0}\frac{\sin x}{x}}",
        ),
        (
            r"Substitute the standard limits \(\lim \frac{1 - \cos x}{x} = 0\) and \(\lim \frac{\sin x}{x} = 1\).",
            r"\frac{0}{1} = 0",
        ),
    ],
    ("limits-derivatives-ch12", "lim-019"): [
        (
            r"Factor out \(\tan x\) from the numerator using \(\sin x = \tan x \cos x\).",
            r"\lim_{x \to 0} \frac{\tan x(1 - \cos x)}{x^3}",
        ),
        (
            r"Split \(x^3 = x \cdot x^2\) to pair each factor with its standard limit.",
            r"\left(\lim_{x \to 0}\frac{\tan x}{x}\right)\left(\lim_{x \to 0}\frac{1 - \cos x}{x^2}\right)",
        ),
        (
            r"Insert the standard limits \(1\) and \(\frac{1}{2}\) and multiply.",
            r"1 \cdot \frac{1}{2} = \frac{1}{2}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-020"): [
        (
            r"Apply the quotient rule to split the limit between numerator and denominator.",
            r"\frac{\lim_{x \to 0}\cos x}{\lim_{x \to 0}(1 + x)}",
        ),
        (
            r"Insert \(\lim_{x \to 0}\cos x = 1\) and evaluate \(\lim_{x \to 0}(1 + x) = 1 + 0 = 1\).",
            r"\frac{1}{1}",
        ),
        (
            r"Simplify the quotient.",
            r"1",
        ),
    ],
    ("limits-derivatives-ch12", "lim-021"): [
        (
            r"Split the sum over the common denominator \(2x\).",
            r"\lim_{x \to 0}\frac{\sin 3x}{2x} + \lim_{x \to 0}\frac{5x}{2x}",
        ),
        (
            r"Match the angle \(3x\) in the first limit and cancel \(x\) in the second.",
            r"\frac{3}{2}\lim_{x \to 0}\frac{\sin 3x}{3x} + \frac{5}{2}",
        ),
        (
            r"Apply \(\lim \frac{\sin u}{u} = 1\) and add the two fractions.",
            r"\frac{3}{2}(1) + \frac{5}{2} = \frac{8}{2} = 4",
        ),
    ],
    ("limits-derivatives-ch12", "lim-022"): [
        (
            r"Multiply and divide by \(4x\) and \(2x\) so each sine is paired with its own angle.",
            r"\lim_{x \to 0}\left(\frac{\sin 4x}{4x} \cdot \frac{2x}{\sin 2x} \cdot \frac{4x}{2x}\right)",
        ),
        (
            r"Cancel \(x\) in \(\frac{4x}{2x} = 2\) and apply the product rule for limits.",
            r"2 \cdot \left(\lim_{x \to 0}\frac{\sin 4x}{4x}\right) \cdot \left(\lim_{x \to 0}\frac{2x}{\sin 2x}\right)",
        ),
        (
            r"Evaluate each fundamental sine limit as \(1\) and multiply.",
            r"2 \cdot 1 \cdot 1 = 2",
        ),
    ],
    ("limits-derivatives-ch12", "lim-023"): [
        (
            r"Pair \(\tan 3x\) with \(3x\) and \(\sin x\) with \(x\), balancing with the factor \(3\).",
            r"\lim_{x \to 0}\left(\frac{\tan 3x}{3x} \cdot \frac{x}{\sin x} \cdot 3\right)",
        ),
        (
            r"Apply the product rule to separate the two standard limits.",
            r"3 \cdot \left(\lim_{x \to 0}\frac{\tan 3x}{3x}\right) \cdot \left(\lim_{x \to 0}\frac{x}{\sin x}\right)",
        ),
        (
            r"Evaluate both trigonometric limits as \(1\) and multiply.",
            r"3 \cdot 1 \cdot 1 = 3",
        ),
    ],
    ("limits-derivatives-ch12", "lim-024"): [
        (
            r"Add and subtract \(1\) in the numerator to isolate two standard cosine limits.",
            r"\lim_{x \to 0}\frac{(1 - \cos 4x) - (1 - \cos 2x)}{x^2}",
        ),
        (
            r"Split into two separate fractions.",
            r"\lim_{x \to 0}\frac{1 - \cos 4x}{x^2} - \lim_{x \to 0}\frac{1 - \cos 2x}{x^2}",
        ),
        (
            r"Apply \(\lim_{x \to 0}\frac{1 - \cos kx}{x^2} = \frac{k^2}{2}\) to each term.",
            r"\frac{4^2}{2} - \frac{2^2}{2} = \frac{16}{2} - \frac{4}{2}",
        ),
        (
            r"Simplify and subtract.",
            r"8 - 2 = 6",
        ),
    ],
    ("limits-derivatives-ch12", "lim-025"): [
        (
            r"Rewrite the numerator using \(1 - \cos 2\theta = 2\sin^2\theta\) with \(\theta = 3x\).",
            r"\lim_{x \to 0} \frac{2\sin^2 3x}{x^2}",
        ),
        (
            r"Multiply and divide by \(9\) so \((3x)^2 = 9x^2\) sits under \(\sin^2 3x\).",
            r"2 \cdot 9 \lim_{x \to 0} \left(\frac{\sin 3x}{3x}\right)^2",
        ),
        (
            r"Apply \(\lim_{u \to 0}\frac{\sin u}{u} = 1\) and simplify.",
            r"18 \cdot (1)^2 = 18",
        ),
    ],
    ("limits-derivatives-ch12", "lim-026"): [
        (
            r"Apply \(\sin C - \sin D = 2\cos\!\left(\frac{C + D}{2}\right)\sin\!\left(\frac{C - D}{2}\right)\) with \(C = 2x + 2h, D = 2x\).",
            r"\frac{2\cos\!\left(\frac{4x + 2h}{2}\right)\sin\!\left(\frac{2h}{2}\right)}{h}",
        ),
        (
            r"Simplify the half-sum and half-difference angles.",
            r"2\cos(2x + h) \cdot \frac{\sin h}{h}",
        ),
        (
            r"Take \(h \to 0\), applying \(\cos(2x + h) \to \cos 2x\) and \(\frac{\sin h}{h} \to 1\).",
            r"2\cos(2x) \cdot 1 = 2\cos 2x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-028"): [
        (
            r"Rewrite the numerator using \(\sin x - \cos x = \sqrt{2}\sin\!\left(x - \frac{\pi}{4}\right)\).",
            r"\lim_{x \to \pi/4} \frac{\sqrt{2}\sin\!\left(x - \frac{\pi}{4}\right)}{x - \frac{\pi}{4}}",
        ),
        (
            r"Substitute \(h = x - \frac{\pi}{4}\), so \(h \to 0\) as \(x \to \frac{\pi}{4}\).",
            r"\sqrt{2}\lim_{h \to 0} \frac{\sin h}{h}",
        ),
        (
            r"Apply the fundamental sine limit.",
            r"\sqrt{2} \cdot 1 = \sqrt{2}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-030"): [
        (
            r"Recall the standard general exponential limit formula.",
            r"\lim_{x \to 0} \frac{a^x - 1}{x} = \log a \qquad (a > 0)",
        ),
        (
            r"Match the base \(a = 2\) to the given limit.",
            r"\lim_{x \to 0} \frac{2^x - 1}{x} = \log 2",
        ),
        (
            r"Confirm numerically near \(x = 0\): e.g., \(\frac{2^{0.001} - 1}{0.001} \approx 0.6934 \approx \log 2\).",
            r"\log 2",
        ),
    ],
    ("limits-derivatives-ch12", "lim-031"): [
        (
            r"Pair \(\log(1 + 2x)\) with \(2x\) and \(\sin x\) with \(x\), balancing with the factor \(2\).",
            r"\lim_{x \to 0}\left(\frac{\log(1 + 2x)}{2x} \cdot \frac{x}{\sin x} \cdot 2\right)",
        ),
        (
            r"Separate into two standard limits using the product rule.",
            r"2 \cdot \left(\lim_{x \to 0}\frac{\log(1 + 2x)}{2x}\right) \cdot \left(\lim_{x \to 0}\frac{x}{\sin x}\right)",
        ),
        (
            r"Evaluate both standard limits as \(1\) and multiply.",
            r"2 \cdot 1 \cdot 1 = 2",
        ),
    ],
    ("limits-derivatives-ch12", "lim-032"): [
        (
            r"Multiply and divide by \(3\) so the denominator matches the exponent \(3x\).",
            r"\lim_{x \to 0}\left(3 \cdot \frac{e^{3x} - 1}{3x}\right)",
        ),
        (
            r"Factor out \(3\) and set \(u = 3x \to 0\).",
            r"3\lim_{u \to 0}\frac{e^u - 1}{u}",
        ),
        (
            r"Apply \(\lim_{u \to 0}\frac{e^u - 1}{u} = 1\).",
            r"3 \cdot 1 = 3",
        ),
    ],
    ("limits-derivatives-ch12", "lim-033"): [
        (
            r"Subtract and add \(1\) in the numerator to isolate two standard exponential limits.",
            r"\lim_{x \to 0}\frac{(5^x - 1) - (3^x - 1)}{x}",
        ),
        (
            r"Split into the difference of two limits.",
            r"\lim_{x \to 0}\frac{5^x - 1}{x} - \lim_{x \to 0}\frac{3^x - 1}{x}",
        ),
        (
            r"Apply \(\lim_{x \to 0}\frac{a^x - 1}{x} = \log a\) to each term and combine.",
            r"\log 5 - \log 3 = \log\frac{5}{3}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-035"): [
        (
            r"Substitute \(f(x) = x^2\) and \(a = 2\) into the definition \(f'(a) = \lim_{h \to 0}\frac{f(a+h)-f(a)}{h}\).",
            r"f'(2) = \lim_{h \to 0} \frac{(2 + h)^2 - 2^2}{h}",
        ),
        (
            r"Expand \((2 + h)^2 = 4 + 4h + h^2\) and subtract \(4\).",
            r"\lim_{h \to 0} \frac{4 + 4h + h^2 - 4}{h} = \lim_{h \to 0} \frac{4h + h^2}{h}",
        ),
        (
            r"Factor out \(h\) and cancel it with the denominator (since \(h \ne 0\)).",
            r"\lim_{h \to 0} (4 + h)",
        ),
        (
            r"Substitute \(h = 0\) to evaluate the derivative.",
            r"f'(2) = 4 + 0 = 4",
        ),
    ],
    ("limits-derivatives-ch12", "lim-038"): [
        (
            r"Write the instantaneous velocity as the derivative of distance \(s(t) = 4.9t^2\).",
            r"v(t) = \frac{ds}{dt} = \frac{d}{dt}(4.9t^2)",
        ),
        (
            r"Apply the constant-multiple and power rules.",
            r"v(t) = 4.9 \cdot (2t) = 9.8t",
        ),
        (
            r"Substitute \(t = 1\text{ s}\) to find the instantaneous speed.",
            r"v(1) = 9.8(1) = 9.8\text{ m/s}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-039"): [
        (
            r"Differentiate \(f(x) = x^4 + 2x\) term by term using the power rule.",
            r"f'(x) = 4x^{4 - 1} + 2(1) = 4x^3 + 2",
        ),
        (
            r"Substitute \(x = 1\) into \(f'(x)\).",
            r"f'(1) = 4(1)^3 + 2",
        ),
        (
            r"Evaluate the power and add.",
            r"f'(1) = 4 + 2 = 6",
        ),
    ],
    ("limits-derivatives-ch12", "lim-040"): [
        (
            r"Rewrite \(f(x) = \frac{1}{x}\) using a negative exponent.",
            r"f(x) = x^{-1}",
        ),
        (
            r"Apply the power rule \(\frac{d}{dx}(x^n) = nx^{n-1}\) with \(n = -1\).",
            r"f'(x) = (-1)x^{-1 - 1} = -x^{-2} = -\frac{1}{x^2}",
        ),
        (
            r"Substitute \(x = 3\) and evaluate the square.",
            r"f'(3) = -\frac{1}{3^2} = -\frac{1}{9}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-041"): [
        (
            r"Split the derivative across both terms using linearity.",
            r"f'(x) = 4\frac{d}{dx}(\sqrt{x}) - \frac{d}{dx}(2)",
        ),
        (
            r"Insert \(\frac{d}{dx}(\sqrt{x}) = \frac{1}{2\sqrt{x}}\) and \(\frac{d}{dx}(2) = 0\).",
            r"f'(x) = 4 \cdot \frac{1}{2\sqrt{x}} - 0",
        ),
        (
            r"Cancel the factor of \(2\) in numerator and denominator.",
            r"f'(x) = \frac{2}{\sqrt{x}}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-042"): [
        (
            r"Identify the parameters \(a = 2, b = 3, n = 5\) in \((ax + b)^n\).",
            r"f'(x) = 5 \cdot 2(2x + 3)^{5 - 1}",
        ),
        (
            r"Simplify the coefficient and exponent.",
            r"f'(x) = 10(2x + 3)^4",
        ),
        (
            r"Substitute \(x = -1\) into \(f'(x)\).",
            r"f'(-1) = 10\bigl(2(-1) + 3\bigr)^4 = 10(1)^4 = 10",
        ),
    ],
    ("limits-derivatives-ch12", "lim-044"): [
        (
            r"Split the derivative term by term and pull out constant factors.",
            r"y' = \frac{d}{dx}(x^5) - 4\frac{d}{dx}(x^3) + 7\frac{d}{dx}(x) - \frac{d}{dx}(2)",
        ),
        (
            r"Apply the power rule to each term (constant derivative is \(0\)).",
            r"y' = 5x^4 - 4(3x^2) + 7(1) - 0",
        ),
        (
            r"Multiply coefficients to simplify.",
            r"y' = 5x^4 - 12x^2 + 7",
        ),
    ],
    ("limits-derivatives-ch12", "lim-045"): [
        (
            r"Identify the two factors \(u = x\) and \(v = \sin x\) and differentiate each.",
            r"u' = 1, \qquad v' = \cos x",
        ),
        (
            r"Substitute into the product rule \(y' = u'v + uv'\).",
            r"y' = (1)\sin x + x(\cos x)",
        ),
        (
            r"Simplify to write the final derivative.",
            r"y' = \sin x + x\cos x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-046"): [
        (
            r"Label numerator \(u = x + 1\) and denominator \(v = x^2 + 1\), then differentiate each.",
            r"u' = 1, \qquad v' = 2x",
        ),
        (
            r"Substitute into the quotient rule \(y' = \frac{u'v - uv'}{v^2}\).",
            r"y' = \frac{1\cdot(x^2 + 1) - (x + 1)(2x)}{(x^2 + 1)^2}",
        ),
        (
            r"Expand both products in the numerator.",
            r"y' = \frac{x^2 + 1 - 2x^2 - 2x}{(x^2 + 1)^2}",
        ),
        (
            r"Combine like terms in the numerator.",
            r"y' = \frac{1 - 2x - x^2}{(x^2 + 1)^2}",
        ),
    ],
    ("limits-derivatives-ch12", "lim-047"): [
        (
            r"Differentiate both terms using \((\sin x)' = \cos x\) and \((\cos x)' = -\sin x\).",
            r"f'(x) = \cos x - \sin x",
        ),
        (
            r"Substitute \(x = \frac{\pi}{4}\) into \(f'(x)\).",
            r"f'\!\left(\frac{\pi}{4}\right) = \cos\frac{\pi}{4} - \sin\frac{\pi}{4}",
        ),
        (
            r"Insert the exact values \(\frac{1}{\sqrt{2}}\) and subtract.",
            r"\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}} = 0",
        ),
    ],
    ("limits-derivatives-ch12", "lim-048"): [
        (
            r"Split the derivative across both terms and pull out constants.",
            r"y' = 5\frac{d}{dx}(\sin x) - 2\frac{d}{dx}(\cos x)",
        ),
        (
            r"Insert \((\sin x)' = \cos x\) and \((\cos x)' = -\sin x\).",
            r"y' = 5(\cos x) - 2(-\sin x)",
        ),
        (
            r"Resolve the double negative sign.",
            r"y' = 5\cos x + 2\sin x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-049"): [
        (
            r"Label the two factors \(u = x\) and \(v = \tan x\) and differentiate each.",
            r"u' = 1, \qquad v' = \sec^2 x",
        ),
        (
            r"Substitute into the product rule \(y' = u'v + uv'\).",
            r"y' = (1)\tan x + x(\sec^2 x)",
        ),
        (
            r"Clean up the expression.",
            r"y' = \tan x + x\sec^2 x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-050"): [
        (
            r"Split the derivative across the sum.",
            r"y' = \frac{d}{dx}(\tan x) + \frac{d}{dx}(\cot x)",
        ),
        (
            r"Insert the standard derivatives \((\tan x)' = \sec^2 x\) and \((\cot x)' = -\csc^2 x\).",
            r"y' = \sec^2 x + (-\csc^2 x)",
        ),
        (
            r"Simplify the sign.",
            r"y' = \sec^2 x - \csc^2 x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-051"): [
        (
            r"Split the derivative across the sum.",
            r"y' = \frac{d}{dx}(\sec x) + \frac{d}{dx}(\tan x)",
        ),
        (
            r"Insert \((\sec x)' = \sec x \tan x\) and \((\tan x)' = \sec^2 x\).",
            r"y' = \sec x \tan x + \sec^2 x",
        ),
        (
            r"Factor out the common term \(\sec x\).",
            r"y' = \sec x(\sec x + \tan x)",
        ),
    ],
    ("limits-derivatives-ch12", "lim-052"): [
        (
            r"Split the derivative term by term and pull out constant factors.",
            r"y' = 3\frac{d}{dx}(\cot x) + 5\frac{d}{dx}(\csc x)",
        ),
        (
            r"Insert \((\cot x)' = -\csc^2 x\) and \((\csc x)' = -\csc x \cot x\).",
            r"y' = 3(-\csc^2 x) + 5(-\csc x \cot x)",
        ),
        (
            r"Simplify the signs.",
            r"y' = -3\csc^2 x - 5\csc x \cot x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-053"): [
        (
            r"Match \(y = \sin^2 x\) to \(\sin^n x\) with \(n = 2\) and apply \(\frac{d}{dx}(\sin^n x) = n\sin^{n-1} x \cos x\).",
            r"y' = 2\sin^{2 - 1} x \cdot \cos x",
        ),
        (
            r"Simplify the exponent.",
            r"y' = 2\sin x \cos x",
        ),
        (
            r"Apply the double-angle identity \(2\sin x \cos x = \sin 2x\).",
            r"y' = \sin 2x",
        ),
    ],
    ("limits-derivatives-ch12", "lim-060"): [
        (
            r"Substitute \(h = \pi - x\); as \(x \to \pi\), we have \(h \to 0\).",
            r"\lim_{h \to 0} \frac{\sin h}{\pi h}",
        ),
        (
            r"Factor out the constant \(\frac{1}{\pi}\) outside the limit.",
            r"\frac{1}{\pi}\lim_{h \to 0} \frac{\sin h}{h}",
        ),
        (
            r"Apply the fundamental sine limit \(\lim_{h \to 0}\frac{\sin h}{h} = 1\).",
            r"\frac{1}{\pi} \cdot 1 = \frac{1}{\pi}",
        ),
    ],

    # =========================================================================
    # VECTOR ALGEBRA (33 terse cards -> 3–4 steps each)
    # =========================================================================
    ("vector-algebra-ch10", "vec-002"): [
        (
            r"Read off the scalar components \(x = 2, y = 3, z = 6\) and substitute into \(\sqrt{x^2 + y^2 + z^2}\).",
            r"|\vec{r}| = \sqrt{2^2 + 3^2 + 6^2}",
        ),
        (
            r"Evaluate each square and sum them.",
            r"|\vec{r}| = \sqrt{4 + 9 + 36} = \sqrt{49}",
        ),
        (
            r"Take the positive square root.",
            r"|\vec{r}| = 7",
        ),
    ],
    ("vector-algebra-ch10", "vec-003"): [
        (
            r"Compute the magnitude \(r = |\vec{r}|\) using the components \((2, -3, 6)\).",
            r"r = \sqrt{2^2 + (-3)^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7",
        ),
        (
            r"Divide each scalar component by \(r = 7\) to find \(l, m, n\).",
            r"l = \frac{2}{7}, \qquad m = -\frac{3}{7}, \qquad n = \frac{6}{7}",
        ),
        (
            r"Verify using \(l^2 + m^2 + n^2 = \frac{4 + 9 + 36}{49} = 1\) and write the tuple.",
            r"(l, m, n) = \left(\frac{2}{7},\ -\frac{3}{7},\ \frac{6}{7}\right)",
        ),
    ],
    ("vector-algebra-ch10", "vec-005"): [
        (
            r"Compute the norm of the direction ratios \((a, b, c) = (1, -2, 2)\).",
            r"\sqrt{a^2 + b^2 + c^2} = \sqrt{1^2 + (-2)^2 + 2^2}",
        ),
        (
            r"Evaluate the sum under the radical and take the square root.",
            r"\sqrt{1 + 4 + 4} = \sqrt{9} = 3",
        ),
        (
            r"Divide each direction ratio by \(3\) to obtain the direction cosines.",
            r"(l, m, n) = \left(\frac{1}{3},\ -\frac{2}{3},\ \frac{2}{3}\right)",
        ),
    ],
    ("vector-algebra-ch10", "vec-006"): [
        (
            r"Compute the magnitude of \(\vec{v} = \hat{i} + \hat{j} + \hat{k}\).",
            r"|\vec{v}| = \sqrt{1^2 + 1^2 + 1^2} = \sqrt{3}",
        ),
        (
            r"Divide each component by \(|\vec{v}| = \sqrt{3}\) to get the direction cosines.",
            r"l = \frac{1}{\sqrt{3}}, \qquad m = \frac{1}{\sqrt{3}}, \qquad n = \frac{1}{\sqrt{3}}",
        ),
        (
            r"Since \(\cos\alpha = \cos\beta = \cos\gamma\), the vector is equally inclined to \(OX, OY, OZ\).",
            r"\left(\frac{1}{\sqrt{3}},\ \frac{1}{\sqrt{3}},\ \frac{1}{\sqrt{3}}\right)",
        ),
    ],
    ("vector-algebra-ch10", "vec-007"): [
        (
            r"Compute the magnitude \(|\vec{a}|\) of \(\vec{a} = 2\hat{i} - \hat{j} + 2\hat{k}\).",
            r"|\vec{a}| = \sqrt{2^2 + (-1)^2 + 2^2} = \sqrt{4 + 1 + 4} = 3",
        ),
        (
            r"Substitute \(\vec{a}\) and \(|\vec{a}| = 3\) into \(\hat{a} = \frac{\vec{a}}{|\vec{a}|}\).",
            r"\hat{a} = \frac{1}{3}(2\hat{i} - \hat{j} + 2\hat{k})",
        ),
        (
            r"Distribute \(\frac{1}{3}\) to each component.",
            r"\hat{a} = \frac{2}{3}\hat{i} - \frac{1}{3}\hat{j} + \frac{2}{3}\hat{k}",
        ),
    ],
    ("vector-algebra-ch10", "vec-008"): [
        (
            r"Compute the magnitude of the given direction vector \(\vec{a} = 2\hat{i} - 2\hat{j} + \hat{k}\).",
            r"|\vec{a}| = \sqrt{2^2 + (-2)^2 + 1^2} = \sqrt{4 + 4 + 1} = 3",
        ),
        (
            r"Form the unit vector \(\hat{a} = \frac{\vec{a}}{|\vec{a}|}\).",
            r"\hat{a} = \frac{1}{3}(2\hat{i} - 2\hat{j} + \hat{k})",
        ),
        (
            r"Scale \(\hat{a}\) by the required magnitude \(k = 9\).",
            r"\vec{v} = 9 \cdot \frac{1}{3}(2\hat{i} - 2\hat{j} + \hat{k}) = 3(2\hat{i} - 2\hat{j} + \hat{k}) = 6\hat{i} - 6\hat{j} + 3\hat{k}",
        ),
    ],
    ("vector-algebra-ch10", "vec-009"): [
        (
            r"Set the magnitude of \(\lambda\vec{a}\) equal to \(1\) and apply \(|\lambda\vec{a}| = |\lambda|\,|\vec{a}|\).",
            r"|\lambda|\,|\vec{a}| = 1",
        ),
        (
            r"Substitute the given magnitude \(|\vec{a}| = 4\).",
            r"4|\lambda| = 1 \implies |\lambda| = \frac{1}{4}",
        ),
        (
            r"Remove the absolute value to include both positive and negative scalars.",
            r"\lambda = \pm\frac{1}{4}",
        ),
    ],
    ("vector-algebra-ch10", "vec-011"): [
        (
            r"Apply the triangle law to the first pair \(\overrightarrow{AB} + \overrightarrow{BC}\).",
            r"\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}",
        ),
        (
            r"Apply the triangle law again to combine \(\overrightarrow{AC} + \overrightarrow{CD}\).",
            r"\overrightarrow{AC} + \overrightarrow{CD} = \overrightarrow{AD}",
        ),
        (
            r"Subtract \(\overrightarrow{AD}\) from the result.",
            r"\overrightarrow{AD} - \overrightarrow{AD} = \vec{0}",
        ),
    ],
    ("vector-algebra-ch10", "vec-012"): [
        (
            r"Find the first diagonal \(\vec{d}_1 = \vec{a} + \vec{b}\) by adding matching components.",
            r"\vec{d}_1 = (2 + 1)\hat{i} + (-4 - 2)\hat{j} + (5 - 3)\hat{k} = 3\hat{i} - 6\hat{j} + 2\hat{k}",
        ),
        (
            r"Set up the second diagonal \(\vec{d}_2 = \vec{b} - \vec{a}\) component by component.",
            r"\vec{d}_2 = (1 - 2)\hat{i} + (-2 - (-4))\hat{j} + (-3 - 5)\hat{k}",
        ),
        (
            r"Simplify each component of \(\vec{d}_2\).",
            r"\vec{d}_2 = -\hat{i} + 2\hat{j} - 8\hat{k}",
        ),
    ],
    ("vector-algebra-ch10", "vec-013"): [
        (
            r"Recall the closed triangle law around vertices \(A \to B \to C \to A\).",
            r"\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}",
        ),
        (
            r"Use the negative vector relation \(\overrightarrow{CA} = -\overrightarrow{AC}\) to rewrite the identity.",
            r"\overrightarrow{AB} + \overrightarrow{BC} - \overrightarrow{AC} = \vec{0}",
        ),
        (
            r"State the simplified value of the expression directly.",
            r"\vec{0}",
        ),
    ],
    ("vector-algebra-ch10", "vec-014"): [
        (
            r"Apply the terminal-minus-initial rule \(\overrightarrow{AB} = (x_2 - x_1)\hat{i} + (y_2 - y_1)\hat{j} + (z_2 - z_1)\hat{k}\).",
            r"\overrightarrow{AB} = (4 - 1)\hat{i} + (6 - 2)\hat{j} + (3 - 3)\hat{k}",
        ),
        (
            r"Evaluate each coordinate difference.",
            r"\overrightarrow{AB} = 3\hat{i} + 4\hat{j} + 0\hat{k}",
        ),
        (
            r"Omit the zero \(\hat{k}\) component.",
            r"\overrightarrow{AB} = 3\hat{i} + 4\hat{j}",
        ),
    ],
    ("vector-algebra-ch10", "vec-015"): [
        (
            r"Form the displacement vector \(\overrightarrow{AB}\) (terminal \(B\) minus initial \(A\)).",
            r"\overrightarrow{AB} = (4 - 2)\hat{i} + (3 - 1)\hat{j} + \bigl(-1 - (-2)\bigr)\hat{k} = 2\hat{i} + 2\hat{j} + \hat{k}",
        ),
        (
            r"Compute the square root of the sum of squared components.",
            r"|\overrightarrow{AB}| = \sqrt{2^2 + 2^2 + 1^2} = \sqrt{4 + 4 + 1}",
        ),
        (
            r"Evaluate the square root to get the distance.",
            r"|\overrightarrow{AB}| = \sqrt{9} = 3",
        ),
    ],
    ("vector-algebra-ch10", "vec-016"): [
        (
            r"Multiply each component of \(\vec{a}\) by \(2\) and each component of \(\vec{b}\) by \(3\).",
            r"2\vec{a} = 4\hat{i} - 6\hat{j} + 2\hat{k}, \qquad 3\vec{b} = 3\hat{i} + 9\hat{j} - 6\hat{k}",
        ),
        (
            r"Subtract corresponding components carefully (watch the double negative on \(\hat{k}\)).",
            r"2\vec{a} - 3\vec{b} = (4 - 3)\hat{i} + (-6 - 9)\hat{j} + \bigl(2 - (-6)\bigr)\hat{k}",
        ),
        (
            r"Simplify each scalar coefficient.",
            r"2\vec{a} - 3\vec{b} = \hat{i} - 15\hat{j} + 8\hat{k}",
        ),
    ],
    ("vector-algebra-ch10", "vec-017"): [
        (
            r"Equate the \(\hat{i}\) components of both vectors.",
            r"x = 3",
        ),
        (
            r"Equate the \(\hat{j}\) components of both vectors.",
            r"2 = y \implies y = 2",
        ),
        (
            r"Equate the \(\hat{k}\) components and solve for \(z\).",
            r"-z = 1 \implies z = -1",
        ),
    ],
    ("vector-algebra-ch10", "vec-018"): [
        (
            r"Set up equal ratios of corresponding components for collinear vectors.",
            r"\frac{4}{2} = \frac{6}{p} = \frac{6}{3}",
        ),
        (
            r"Evaluate the known ratio \(\lambda\).",
            r"\frac{4}{2} = \frac{6}{3} = 2",
        ),
        (
            r"Equate \(\frac{6}{p} = 2\) and solve for \(p\).",
            r"2p = 6 \implies p = 3",
        ),
    ],
    ("vector-algebra-ch10", "vec-019"): [
        (
            r"Write the unit vector formula in the \(XY\)-plane at angle \(\theta\) to the positive \(x\)-axis.",
            r"\hat{u} = \cos\theta\,\hat{i} + \sin\theta\,\hat{j}",
        ),
        (
            r"Substitute \(\theta = 30^\circ\).",
            r"\hat{u} = \cos 30^\circ\,\hat{i} + \sin 30^\circ\,\hat{j}",
        ),
        (
            r"Insert the exact values \(\cos 30^\circ = \frac{\sqrt{3}}{2}\) and \(\sin 30^\circ = \frac{1}{2}\).",
            r"\hat{u} = \frac{\sqrt{3}}{2}\hat{i} + \frac{1}{2}\hat{j}",
        ),
    ],
    ("vector-algebra-ch10", "vec-022"): [
        (
            r"Write the position vectors \(\vec{a} = 2\hat{i} + 3\hat{j} - \hat{k}\) and \(\vec{b} = 4\hat{i} - 5\hat{j} + 7\hat{k}\), then add them.",
            r"\vec{a} + \vec{b} = (2 + 4)\hat{i} + (3 - 5)\hat{j} + (-1 + 7)\hat{k}",
        ),
        (
            r"Simplify the component sums.",
            r"\vec{a} + \vec{b} = 6\hat{i} - 2\hat{j} + 6\hat{k}",
        ),
        (
            r"Divide by \(2\) to apply \(\vec{r}_{\text{mid}} = \frac{\vec{a} + \vec{b}}{2}\).",
            r"\vec{r}_{\text{mid}} = 3\hat{i} - \hat{j} + 3\hat{k}",
        ),
    ],
    ("vector-algebra-ch10", "vec-024"): [
        (
            r"Substitute \(|\vec{a}| = 3\), \(|\vec{b}| = 4\), and \(\theta = 60^\circ\) into \(\vec{a}\cdot\vec{b} = |\vec{a}|\,|\vec{b}|\cos\theta\).",
            r"\vec{a} \cdot \vec{b} = 3 \cdot 4 \cdot \cos 60^\circ",
        ),
        (
            r"Insert the exact value \(\cos 60^\circ = \frac{1}{2}\).",
            r"\vec{a} \cdot \vec{b} = 12 \cdot \frac{1}{2}",
        ),
        (
            r"Simplify the product.",
            r"\vec{a} \cdot \vec{b} = 6",
        ),
    ],
    ("vector-algebra-ch10", "vec-025"): [
        (
            r"Substitute \(|\vec{a}| = 4\), \(|\vec{b}| = 3\), and \(\vec{a}\cdot\vec{b} = 6\) into \(\cos\theta = \frac{\vec{a}\cdot\vec{b}}{|\vec{a}|\,|\vec{b}|}\).",
            r"\cos\theta = \frac{6}{4 \cdot 3} = \frac{6}{12}",
        ),
        (
            r"Reduce the fraction.",
            r"\cos\theta = \frac{1}{2}",
        ),
        (
            r"Select the angle \(\theta \in [0, \pi]\) whose cosine is \(\frac{1}{2}\).",
            r"\theta = \frac{\pi}{3}",
        ),
    ],
    ("vector-algebra-ch10", "vec-026"): [
        (
            r"Set the dot product of the two perpendicular vectors equal to \(0\).",
            r"(2)(1) + (\lambda)(-2) + (1)(3) = 0",
        ),
        (
            r"Multiply and combine the constant terms.",
            r"2 - 2\lambda + 3 = 0 \implies 5 - 2\lambda = 0",
        ),
        (
            r"Isolate \(\lambda\) and divide by \(2\).",
            r"2\lambda = 5 \implies \lambda = \frac{5}{2}",
        ),
    ],
    ("vector-algebra-ch10", "vec-027"): [
        (
            r"Expand the dot product using distributivity and \(\vec{u}\cdot\vec{u} = |\vec{u}|^2\).",
            r"\vec{x}\cdot\vec{x} + \vec{x}\cdot\vec{a} - \vec{a}\cdot\vec{x} - \vec{a}\cdot\vec{a} = 12",
        ),
        (
            r"Cancel \(\vec{x}\cdot\vec{a} - \vec{a}\cdot\vec{x} = 0\) and write squared magnitudes.",
            r"|\vec{x}|^2 - |\vec{a}|^2 = 12",
        ),
        (
            r"Substitute \(|\vec{a}| = 1\) (since \(\vec{a}\) is a unit vector).",
            r"|\vec{x}|^2 - 1 = 12 \implies |\vec{x}|^2 = 13",
        ),
        (
            r"Take the positive square root.",
            r"|\vec{x}| = \sqrt{13}",
        ),
    ],
    ("vector-algebra-ch10", "vec-028"): [
        (
            r"Write the missing \(\hat{k}\) component of the first vector as \(0\hat{k}\).",
            r"(2\hat{i} + 3\hat{j} + 0\hat{k}) \cdot (1\hat{i} - 1\hat{j} + 5\hat{k})",
        ),
        (
            r"Cross-terms vanish (\(\hat{i}\cdot\hat{j} = \hat{j}\cdot\hat{k} = \hat{k}\cdot\hat{i} = 0\)); keep matching basis products.",
            r"(2)(1) + (3)(-1) + (0)(5)",
        ),
        (
            r"Evaluate each product and add.",
            r"2 - 3 + 0 = -1",
        ),
    ],
    ("vector-algebra-ch10", "vec-031"): [
        (
            r"Compute the dot product \(\vec{a}\cdot\vec{b}\) for \(\vec{a} = 2\hat{i} + \hat{j}\) and \(\vec{b} = 3\hat{i} + 4\hat{j}\).",
            r"\vec{a}\cdot\vec{b} = (2)(3) + (1)(4) = 6 + 4 = 10",
        ),
        (
            r"Compute the squared magnitude \(|\vec{b}|^2\).",
            r"|\vec{b}|^2 = 3^2 + 4^2 = 9 + 16 = 25",
        ),
        (
            r"Form the scalar multiplier \(\frac{\vec{a}\cdot\vec{b}}{|\vec{b}|^2}\) and reduce it.",
            r"\frac{10}{25} = \frac{2}{5}",
        ),
        (
            r"Multiply \(\vec{b}\) by \(\frac{2}{5}\) to obtain the projection vector.",
            r"\frac{2}{5}(3\hat{i} + 4\hat{j}) = \frac{6}{5}\hat{i} + \frac{8}{5}\hat{j}",
        ),
    ],
    ("vector-algebra-ch10", "vec-034"): [
        (
            r"Substitute \(|\vec{a}| = 3\), \(|\vec{b}| = 4\), and \(\vec{a}\cdot\vec{b} = 6\) into the squared-sum identity.",
            r"|\vec{a} + \vec{b}|^2 = 3^2 + 2(6) + 4^2",
        ),
        (
            r"Evaluate the squares and product, then sum them.",
            r"|\vec{a} + \vec{b}|^2 = 9 + 12 + 16 = 37",
        ),
        (
            r"Take the positive square root.",
            r"|\vec{a} + \vec{b}| = \sqrt{37}",
        ),
    ],
    ("vector-algebra-ch10", "vec-035"): [
        (
            r"Substitute \(|\vec{a}| = 2\), \(|\vec{b}| = 3\), and \(\vec{a}\cdot\vec{b} = 4\) into the squared-difference identity.",
            r"|\vec{a} - \vec{b}|^2 = 2^2 - 2(4) + 3^2",
        ),
        (
            r"Evaluate the squares and product, then combine.",
            r"|\vec{a} - \vec{b}|^2 = 4 - 8 + 9 = 5",
        ),
        (
            r"Take the positive square root.",
            r"|\vec{a} - \vec{b}| = \sqrt{5}",
        ),
    ],
    ("vector-algebra-ch10", "vec-038"): [
        (
            r"Substitute \(\theta = \frac{\pi}{3}\) into the unit-vector distance formula \(|\hat{a} - \hat{b}| = 2\sin\frac{\theta}{2}\).",
            r"|\hat{a} - \hat{b}| = 2\sin\!\left(\frac{\pi/3}{2}\right) = 2\sin\!\left(\frac{\pi}{6}\right)",
        ),
        (
            r"Insert the exact value \(\sin\frac{\pi}{6} = \frac{1}{2}\).",
            r"|\hat{a} - \hat{b}| = 2 \cdot \frac{1}{2}",
        ),
        (
            r"Simplify the product.",
            r"|\hat{a} - \hat{b}| = 1",
        ),
    ],
    ("vector-algebra-ch10", "vec-042"): [
        (
            r"Take magnitudes on both sides of \(\vec{a}\times\vec{b} = |\vec{a}|\,|\vec{b}|\sin\theta\,\hat{n}\) (with \(|\hat{n}| = 1\)).",
            r"|\vec{a} \times \vec{b}| = 3 \cdot 4 \cdot \sin 60^\circ",
        ),
        (
            r"Insert the exact value \(\sin 60^\circ = \frac{\sqrt{3}}{2}\).",
            r"|\vec{a} \times \vec{b}| = 12 \cdot \frac{\sqrt{3}}{2}",
        ),
        (
            r"Simplify the fraction.",
            r"|\vec{a} \times \vec{b}| = 6\sqrt{3}",
        ),
    ],
    ("vector-algebra-ch10", "vec-043"): [
        (
            r"Expand the cross product using distributivity.",
            r"\vec{a}\times\vec{a} + \vec{a}\times\vec{b} - \vec{b}\times\vec{a} - \vec{b}\times\vec{b}",
        ),
        (
            r"Drop the self cross products since \(\vec{a}\times\vec{a} = \vec{0}\) and \(\vec{b}\times\vec{b} = \vec{0}\).",
            r"\vec{a}\times\vec{b} - \vec{b}\times\vec{a}",
        ),
        (
            r"Apply anti-commutativity (\(\vec{b}\times\vec{a} = -\vec{a}\times\vec{b}\)) and combine like terms.",
            r"\vec{a}\times\vec{b} - (-\vec{a}\times\vec{b}) = 2(\vec{a} \times \vec{b})",
        ),
    ],
    ("vector-algebra-ch10", "vec-044"): [
        (
            r"A zero cross product means the two vectors are parallel, so their components are proportional.",
            r"\frac{2}{1} = \frac{6}{\lambda} = \frac{27}{\mu}",
        ),
        (
            r"Equate the first two ratios and solve for \(\lambda\).",
            r"2 = \frac{6}{\lambda} \implies \lambda = 3",
        ),
        (
            r"Equate the first and third ratios and solve for \(\mu\).",
            r"2 = \frac{27}{\mu} \implies \mu = \frac{27}{2}",
        ),
    ],
    ("vector-algebra-ch10", "vec-045"): [
        (
            r"Distribute the cross product across the sum.",
            r"\hat{i} \times (\hat{j} + \hat{k}) = (\hat{i} \times \hat{j}) + (\hat{i} \times \hat{k})",
        ),
        (
            r"Apply the clockwise cyclic rule for \(\hat{i}\times\hat{j}\) and anti-clockwise rule for \(\hat{i}\times\hat{k}\).",
            r"\hat{i} \times \hat{j} = \hat{k}, \qquad \hat{i} \times \hat{k} = -\hat{j}",
        ),
        (
            r"Substitute both basis products back into the sum.",
            r"\hat{k} - \hat{j}",
        ),
    ],
    ("vector-algebra-ch10", "vec-046"): [
        (
            r"Write the \(3 \times 3\) determinant with \(\hat{i}, \hat{j}, \hat{k}\) in the top row.",
            r"\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -1 \\ 1 & -1 & 2 \end{vmatrix}",
        ),
        (
            r"Expand along the first row into three \(2 \times 2\) minors (alternating \(+, -, +\) signs).",
            r"\hat{i}\begin{vmatrix} 1 & -1 \\ -1 & 2 \end{vmatrix} - \hat{j}\begin{vmatrix} 2 & -1 \\ 1 & 2 \end{vmatrix} + \hat{k}\begin{vmatrix} 2 & 1 \\ 1 & -1 \end{vmatrix}",
        ),
        (
            r"Evaluate each \(2 \times 2\) determinant (\(ad - bc\)).",
            r"(2 - 1)\hat{i} - \bigl(4 - (-1)\bigr)\hat{j} + (-2 - 1)\hat{k}",
        ),
        (
            r"Simplify each component coefficient.",
            r"\hat{i} - 5\hat{j} - 3\hat{k}",
        ),
    ],
    ("vector-algebra-ch10", "vec-047"): [
        (
            r"Since \(\vec{a} \times \vec{b}\) is a unit vector, substitute \(|\vec{a}\times\vec{b}| = 1\) into the sine formula.",
            r"\sin\theta = \frac{1}{3 \cdot \frac{\sqrt{2}}{3}}",
        ),
        (
            r"Cancel the factor of \(3\) in the denominator.",
            r"\sin\theta = \frac{1}{\sqrt{2}}",
        ),
        (
            r"Choose the acute angle \(\theta \in \left[0, \frac{\pi}{2}\right]\) whose sine is \(\frac{1}{\sqrt{2}}\).",
            r"\theta = \frac{\pi}{4}",
        ),
    ],
    ("vector-algebra-ch10", "vec-050"): [
        (
            r"Write the \(3 \times 3\) determinant for \(\vec{a} \times \vec{b}\).",
            r"\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 1 & 4 \\ 1 & -1 & 1 \end{vmatrix}",
        ),
        (
            r"Expand along the first row and compute each \(2 \times 2\) minor.",
            r"\bigl(1 - (-4)\bigr)\hat{i} - (3 - 4)\hat{j} + (-3 - 1)\hat{k} = 5\hat{i} + \hat{j} - 4\hat{k}",
        ),
        (
            r"Compute the magnitude \(|\vec{a} \times \vec{b}|\) to find the parallelogram area.",
            r"\text{Area} = \sqrt{5^2 + 1^2 + (-4)^2} = \sqrt{25 + 1 + 16}",
        ),
        (
            r"Sum under the square root and attach units.",
            r"\text{Area} = \sqrt{42}\text{ sq units}",
        ),
    ],
}
