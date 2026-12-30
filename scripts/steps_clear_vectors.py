# -*- coding: utf-8 -*-
"""Clear, beginner-friendly step-by-step solutions for all 59 Vector Algebra cards."""

CLEAR_STEPS_VECTORS: dict[str, list[tuple[str, str]]] = {
    "vec-002": [
        (r"Read the three components \((x, y, z)\) directly from \(\vec{r} = 2\hat{i} + 3\hat{j} + 6\hat{k}\).", r"x = 2,\qquad y = 3,\qquad z = 6"),
        (r"Plug them into the 3D magnitude formula \(|\vec{r}| = \sqrt{x^2 + y^2 + z^2}\).", r"|\vec{r}| = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36}"),
        (r"Add under the root and take the positive square root.", r"\sqrt{49} = 7"),
    ],
    "vec-003": [
        (r"First find the magnitude \(r = |\vec{r}|\) of \(\vec{r} = 2\hat{i} - 3\hat{j} + 6\hat{k}\).", r"r = \sqrt{2^2 + (-3)^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7"),
        (r"Divide each component (keeping its sign!) by the magnitude \(r = 7\).", r"l = \frac{2}{7},\qquad m = -\frac{3}{7},\qquad n = \frac{6}{7}"),
        (r"Quick check: \(l^2 + m^2 + n^2 = \frac{4 + 9 + 36}{49} = \frac{49}{49} = 1\).", r"\left(\frac{2}{7},\ -\frac{3}{7},\ \frac{6}{7}\right)"),
    ],
    "vec-004": [
        (r"Write down the direction cosines \(l = \cos 45^\circ\) and \(m = \cos 60^\circ\).", r"l = \frac{1}{\sqrt{2}},\qquad m = \frac{1}{2},\qquad n = \cos\gamma"),
        (r"Plug into the identity \(l^2 + m^2 + n^2 = 1\) and solve for \(n^2\).", r"\frac{1}{2} + \frac{1}{4} + \cos^2\gamma = 1 \implies \cos^2\gamma = 1 - \frac{3}{4} = \frac{1}{4}"),
        (r"Take the square root — remember BOTH positive and negative roots are allowed for angles in \([0^\circ, 180^\circ]\)!", r"\cos\gamma = \pm\frac{1}{2}"),
        (r"Find the two angles whose cosine is \(+\frac{1}{2}\) and \(-\frac{1}{2}\).", r"\gamma = 60^\circ \text{ or } 120^\circ"),
    ],
    "vec-005": [
        (r"Compute the length factor \(\sqrt{a^2 + b^2 + c^2}\) from the direction ratios \((1, -2, 2)\).", r"\sqrt{1^2 + (-2)^2 + 2^2} = \sqrt{1 + 4 + 4} = \sqrt{9} = 3"),
        (r"Divide each direction ratio by \(3\) to convert ratios into direction cosines.", r"l = \frac{1}{3},\qquad m = -\frac{2}{3},\qquad n = \frac{2}{3}"),
        (r"Verify \(l^2 + m^2 + n^2 = \frac{1 + 4 + 4}{9} = 1\).", r"\left(\frac{1}{3},\ -\frac{2}{3},\ \frac{2}{3}\right)"),
    ],
    "vec-006": [
        (r"Find the magnitude of \(\vec{r} = \hat{i} + \hat{j} + \hat{k}\).", r"|\vec{r}| = \sqrt{1^2 + 1^2 + 1^2} = \sqrt{3}"),
        (r"Divide each component by \(\sqrt{3}\) to get the direction cosines.", r"l = \frac{1}{\sqrt{3}},\qquad m = \frac{1}{\sqrt{3}},\qquad n = \frac{1}{\sqrt{3}}"),
        (r"Since \(l = m = n\) means \(\cos\alpha = \cos\beta = \cos\gamma\), the vector makes the exact same angle with \(OX,\ OY,\ OZ\).", r"\left(\frac{1}{\sqrt{3}},\ \frac{1}{\sqrt{3}},\ \frac{1}{\sqrt{3}}\right)"),
    ],
    "vec-007": [
        (r"Compute the magnitude \(|\vec{a}|\) of \(\vec{a} = 2\hat{i} - \hat{j} + 2\hat{k}\).", r"|\vec{a}| = \sqrt{2^2 + (-1)^2 + 2^2} = \sqrt{4 + 1 + 4} = \sqrt{9} = 3"),
        (r"Divide every component of \(\vec{a}\) by \(|\vec{a}| = 3\) so the new vector has length \(1\).", r"\hat{a} = \frac{2\hat{i} - \hat{j} + 2\hat{k}}{3}"),
        (r"Write out each component cleanly.", r"\frac{2}{3}\hat{i} - \frac{1}{3}\hat{j} + \frac{2}{3}\hat{k}"),
    ],
    "vec-008": [
        (r"First find the magnitude of \(\vec{a} = 2\hat{i} - 2\hat{j} + \hat{k}\).", r"|\vec{a}| = \sqrt{2^2 + (-2)^2 + 1^2} = \sqrt{4 + 4 + 1} = \sqrt{9} = 3"),
        (r"Form the unit vector \(\hat{a} = \frac{\vec{a}}{|\vec{a}|}\) (which has length \(1\)).", r"\hat{a} = \frac{1}{3}(2\hat{i} - 2\hat{j} + \hat{k})"),
        (r"Scale \(\hat{a}\) up to length \(9\) by multiplying by \(9\) (note \(\frac{9}{3} = 3\)).", r"\vec{v} = 9\hat{a} = 3(2\hat{i} - 2\hat{j} + \hat{k}) = 6\hat{i} - 6\hat{j} + 3\hat{k}"),
    ],
    "vec-009": [
        (r"A unit vector has magnitude equal to \(1\), so set \(|\lambda\vec{a}| = 1\).", r"|\lambda\vec{a}| = |\lambda|\,|\vec{a}| = 1"),
        (r"Substitute the given magnitude \(|\vec{a}| = 4\).", r"4|\lambda| = 1 \implies |\lambda| = \frac{1}{4}"),
        (r"Remember absolute value: BOTH positive and negative \(\lambda\) give length \(1\) (just opposite directions).", r"\lambda = \pm\frac{1}{4}"),
    ],
    "vec-011": [
        (r"Apply the triangle law of vector addition step by step from head to tail: \(\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}\).", r"(\overrightarrow{AB} + \overrightarrow{BC}) + \overrightarrow{CD} - \overrightarrow{AD} = \overrightarrow{AC} + \overrightarrow{CD} - \overrightarrow{AD}"),
        (r"Apply the triangle law again: \(\overrightarrow{AC} + \overrightarrow{CD} = \overrightarrow{AD}\).", r"\overrightarrow{AD} - \overrightarrow{AD}"),
        (r"Any vector minus itself equals the zero vector.", r"\vec{0}"),
    ],
    "vec-012": [
        (r"By the parallelogram law, the diagonal starting from the same corner is the sum \(\vec{a} + \vec{b}\).", r"\vec{d}_1 = (2 + 1)\hat{i} + (-4 - 2)\hat{j} + (5 - 3)\hat{k} = 3\hat{i} - 6\hat{j} + 2\hat{k}"),
        (r"The other diagonal connecting the tips of \(\vec{a}\) and \(\vec{b}\) is their difference \(\vec{b} - \vec{a}\).", r"\vec{d}_2 = (1 - 2)\hat{i} + (-2 - (-4))\hat{j} + (-3 - 5)\hat{k}"),
        (r"Be careful with signs (\(-2 + 4 = +2\)) and write both diagonals cleanly.", r"\vec{d}_1 = 3\hat{i} - 6\hat{j} + 2\hat{k},\quad \vec{d}_2 = -\hat{i} + 2\hat{j} - 8\hat{k}"),
    ],
    "vec-013": [
        (r"By the triangle law in \(\triangle ABC\), walking from \(A\) to \(B\) and then \(B\) to \(C\) equals going directly from \(A\) to \(C\).", r"\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}"),
        (r"Substitute \(\overrightarrow{AC}\) into the given expression.", r"\overrightarrow{AC} - \overrightarrow{AC}"),
        (r"Subtracting a vector from itself gives the zero vector.", r"\vec{0}"),
    ],
    "vec-014": [
        (r"To get \(\overrightarrow{AB}\), always subtract START (\(A\)) from END (\(B\)): \(B - A\).", r"\overrightarrow{AB} = (4 - 1)\hat{i} + (6 - 2)\hat{j} + (3 - 3)\hat{k}"),
        (r"Simplify each component.", r"3\hat{i} + 4\hat{j} + 0\hat{k}"),
        (r"Drop the zero \(\hat{k}\) term for a clean final vector.", r"3\hat{i} + 4\hat{j}"),
    ],
    "vec-015": [
        (r"Find the component differences \((B - A)\).", r"\Delta x = 4 - 2 = 2,\qquad \Delta y = 3 - 1 = 2,\qquad \Delta z = -1 - (-2) = 1"),
        (r"Plug into the 3D distance formula \(AB = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}\).", r"\sqrt{2^2 + 2^2 + 1^2} = \sqrt{4 + 4 + 1}"),
        (r"Add and take the square root.", r"\sqrt{9} = 3"),
    ],
    "vec-016": [
        (r"Multiply each component of \(\vec{a}\) by \(2\).", r"2\vec{a} = 4\hat{i} - 6\hat{j} + 2\hat{k}"),
        (r"Multiply each component of \(\vec{b}\) by \(3\).", r"3\vec{b} = 3\hat{i} + 9\hat{j} - 6\hat{k}"),
        (r"Subtract component by component (watch the double minus on \(2 - (-6) = 8\)).", r"(4 - 3)\hat{i} + (-6 - 9)\hat{j} + (2 - (-6))\hat{k} = \hat{i} - 15\hat{j} + 8\hat{k}"),
    ],
    "vec-017": [
        (r"Two vectors are equal only when their corresponding \(\hat{i}\), \(\hat{j}\), and \(\hat{k}\) coefficients match identically.", r"x\hat{i} + 2\hat{j} - z\hat{k} = 3\hat{i} + y\hat{j} + 1\hat{k}"),
        (r"Equate the \(\hat{i}\)- and \(\hat{j}\)-components.", r"x = 3,\qquad y = 2"),
        (r"Equate the \(\hat{k}\)-components and solve for \(z\).", r"-z = 1 \implies z = -1"),
    ],
    "vec-018": [
        (r"Two vectors are collinear (parallel) if their corresponding components are proportional.", r"\frac{4}{2} = \frac{6}{p} = \frac{6}{3}"),
        (r"Compute the known ratio: \(\frac{4}{2} = 2\) (and check \(\frac{6}{3} = 2\)).", r"\frac{6}{p} = 2"),
        (r"Solve for \(p\).", r"p = \frac{6}{2} = 3"),
    ],
    "vec-019": [
        (r"Any unit vector in the \(XY\)-plane at angle \(\theta\) with the positive \(x\)-axis is \(\hat{u} = \cos\theta\,\hat{i} + \sin\theta\,\hat{j}\).", r"\hat{u} = \cos 30^\circ\,\hat{i} + \sin 30^\circ\,\hat{j}"),
        (r"Substitute \(\cos 30^\circ = \frac{\sqrt{3}}{2}\) and \(\sin 30^\circ = \frac{1}{2}\).", r"\frac{\sqrt{3}}{2}\hat{i} + \frac{1}{2}\hat{j}"),
        (r"Quick check on length: \(\left(\frac{\sqrt{3}}{2}\right)^2 + \left(\frac{1}{2}\right)^2 = \frac{3}{4} + \frac{1}{4} = 1\).", r"\frac{\sqrt{3}}{2}\hat{i} + \frac{1}{2}\hat{j} \quad \checkmark"),
    ],
    "vec-022": [
        (r"The midpoint position vector is simply the average of the two endpoint position vectors.", r"\vec{r}_{\text{mid}} = \frac{\vec{p} + \vec{q}}{2}"),
        (r"Add the corresponding components of \(P(2, 3, -1)\) and \(Q(4, -5, 7)\).", r"\frac{(2 + 4)\hat{i} + (3 - 5)\hat{j} + (-1 + 7)\hat{k}}{2} = \frac{6\hat{i} - 2\hat{j} + 6\hat{k}}{2}"),
        (r"Divide every component by \(2\).", r"3\hat{i} - \hat{j} + 3\hat{k}"),
    ],
    "vec-024": [
        (r"Recall the dot product definition \(\vec{a}\cdot\vec{b} = |\vec{a}|\,|\vec{b}|\cos\theta\).", r"\vec{a}\cdot\vec{b} = (3)(4)\cos 60^\circ"),
        (r"Substitute \(\cos 60^\circ = \frac{1}{2}\).", r"12 \times \frac{1}{2}"),
        (r"Simplify.", r"6"),
    ],
    "vec-025": [
        (r"Solve the dot product formula for \(\cos\theta\).", r"\cos\theta = \frac{\vec{a}\cdot\vec{b}}{|\vec{a}|\,|\vec{b}|}"),
        (r"Plug in \(\vec{a}\cdot\vec{b} = 6,\ |\vec{a}| = 4,\ |\vec{b}| = 3\).", r"\cos\theta = \frac{6}{4 \times 3} = \frac{6}{12} = \frac{1}{2}"),
        (r"Find the angle in \([0, \pi]\) whose cosine is \(\frac{1}{2}\).", r"\theta = \frac{\pi}{3}"),
    ],
    "vec-026": [
        (r"Two nonzero vectors are perpendicular if and only if their dot product equals \(0\).", r"\vec{a}\cdot\vec{b} = 0"),
        (r"Compute the component-wise dot product: multiply matching coefficients and add.", r"(2)(1) + (\lambda)(-2) + (1)(3) = 0 \implies 2 - 2\lambda + 3 = 0"),
        (r"Combine constants and solve for \(\lambda\).", r"5 - 2\lambda = 0 \implies \lambda = \frac{5}{2}"),
    ],
    "vec-027": [
        (r"Expand the dot product like a difference of squares: \((\vec{x} - \vec{a})\cdot(\vec{x} + \vec{a}) = |\vec{x}|^2 - |\vec{a}|^2\) (cross terms cancel since \(\vec{x}\cdot\vec{a} = \vec{a}\cdot\vec{x}\)).", r"|\vec{x}|^2 - |\vec{a}|^2 = 12"),
        (r"Since \(\vec{a}\) is a unit vector, \(|\vec{a}| = 1\), so \(|\vec{a}|^2 = 1\).", r"|\vec{x}|^2 - 1 = 12 \implies |\vec{x}|^2 = 13"),
        (r"Take the positive square root (magnitude is never negative).", r"|\vec{x}| = \sqrt{13}"),
    ],
    "vec-028": [
        (r"Write the missing \(\hat{k}\)-component of the first vector explicitly as \(0\hat{k}\).", r"(2\hat{i} + 3\hat{j} + 0\hat{k})\cdot(1\hat{i} - 1\hat{j} + 5\hat{k})"),
        (r"Multiply matching components and add (different basis vectors dot to \(0\)).", r"(2)(1) + (3)(-1) + (0)(5) = 2 - 3 + 0"),
        (r"Finish the arithmetic.", r"-1"),
    ],
    "vec-029": [
        (r"Compute the dot product \(\vec{a}\cdot\vec{b}\) (note \(\vec{b}\) has \(0\hat{j}\)).", r"\vec{a}\cdot\vec{b} = (2)(3) + (-1)(0) + (2)(4) = 6 + 0 + 8 = 14"),
        (r"Find both magnitudes.", r"|\vec{a}| = \sqrt{4 + 1 + 4} = 3,\qquad |\vec{b}| = \sqrt{9 + 0 + 16} = 5"),
        (r"Plug into \(\cos\theta = \frac{\vec{a}\cdot\vec{b}}{|\vec{a}|\,|\vec{b}|}\).", r"\cos\theta = \frac{14}{3 \times 5} = \frac{14}{15} \implies \theta = \cos^{-1}\!\left(\frac{14}{15}\right)"),
    ],
    "vec-030": [
        (r"Compute the dot product \(\vec{a}\cdot\vec{b}\).", r"\vec{a}\cdot\vec{b} = (2)(1) + (3)(2) + (2)(1) = 2 + 6 + 2 = 10"),
        (r"Compute the magnitude of the vector we project ONTO (\(\vec{b}\)).", r"|\vec{b}| = \sqrt{1^2 + 2^2 + 1^2} = \sqrt{6}"),
        (r"Apply \(\text{proj}_{\vec{b}}\vec{a} = \frac{\vec{a}\cdot\vec{b}}{|\vec{b}|}\) and rationalize the denominator by multiplying top and bottom by \(\sqrt{6}\).", r"\frac{10}{\sqrt{6}} = \frac{10\sqrt{6}}{6} = \frac{5\sqrt{6}}{3}"),
    ],
    "vec-031": [
        (r"Compute \(\vec{a}\cdot\vec{b}\) and \(|\vec{b}|^2\) for \(\vec{a} = 2\hat{i} + \hat{j}\) and \(\vec{b} = 3\hat{i} + 4\hat{j}\).", r"\vec{a}\cdot\vec{b} = (2)(3) + (1)(4) = 10,\qquad |\vec{b}|^2 = 3^2 + 4^2 = 25"),
        (r"Plug into the vector projection formula \(\frac{\vec{a}\cdot\vec{b}}{|\vec{b}|^2}\,\vec{b}\) (notice the squared magnitude in the denominator!).", r"\frac{10}{25}(3\hat{i} + 4\hat{j}) = \frac{2}{5}(3\hat{i} + 4\hat{j})"),
        (r"Distribute \(\frac{2}{5}\) across both components.", r"\frac{6}{5}\hat{i} + \frac{8}{5}\hat{j}"),
    ],
    "vec-034": [
        (r"Expand \(|\vec{a} + \vec{b}|^2\) using the dot-product identity.", r"|\vec{a} + \vec{b}|^2 = |\vec{a}|^2 + 2\vec{a}\cdot\vec{b} + |\vec{b}|^2"),
        (r"Substitute \(|\vec{a}| = 3,\ |\vec{b}| = 4,\ \vec{a}\cdot\vec{b} = 6\).", r"3^2 + 2(6) + 4^2 = 9 + 12 + 16 = 37"),
        (r"Take the positive square root to get \(|\vec{a} + \vec{b}|\).", r"\sqrt{37}"),
    ],
    "vec-035": [
        (r"Expand \(|\vec{a} - \vec{b}|^2\) (note the minus sign on the middle term).", r"|\vec{a} - \vec{b}|^2 = |\vec{a}|^2 - 2\vec{a}\cdot\vec{b} + |\vec{b}|^2"),
        (r"Substitute \(|\vec{a}| = 2,\ |\vec{b}| = 3,\ \vec{a}\cdot\vec{b} = 4\).", r"2^2 - 2(4) + 3^2 = 4 - 8 + 9 = 5"),
        (r"Take the positive square root.", r"\sqrt{5}"),
    ],
    "vec-036": [
        (r"Expand \((\vec{a} + \vec{b})\cdot(\vec{a} - \vec{b}) = |\vec{a}|^2 - |\vec{b}|^2\).", r"|\vec{a}|^2 - |\vec{b}|^2 = 8"),
        (r"Substitute \(|\vec{a}| = 8|\vec{b}|\) (so \(|\vec{a}|^2 = 64|\vec{b}|^2\)).", r"64|\vec{b}|^2 - |\vec{b}|^2 = 8 \implies 63|\vec{b}|^2 = 8"),
        (r"Solve for \(|\vec{b}|\) (note \(\sqrt{8} = 2\sqrt{2}\) and \(\sqrt{63} = 3\sqrt{7}\)).", r"|\vec{b}| = \sqrt{\frac{8}{63}} = \frac{2\sqrt{2}}{3\sqrt{7}}"),
        (r"Multiply by \(8\) to find \(|\vec{a}| = 8|\vec{b}|\).", r"|\vec{b}| = \frac{2\sqrt{2}}{3\sqrt{7}},\quad |\vec{a}| = \frac{16\sqrt{2}}{3\sqrt{7}}"),
    ],
    "vec-037": [
        (r"Since \(\vec{a} + \vec{b} + \vec{c} = \vec{0}\), square its magnitude to get \(0\).", r"|\vec{a} + \vec{b} + \vec{c}|^2 = 0"),
        (r"Expand the square of a three-vector sum.", r"|\vec{a}|^2 + |\vec{b}|^2 + |\vec{c}|^2 + 2(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}) = 0"),
        (r"Because all three are unit vectors, each magnitude squared is \(1\): \(1 + 1 + 1 = 3\).", r"3 + 2(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}) = 0"),
        (r"Subtract \(3\) and divide by \(2\).", r"-\frac{3}{2}"),
    ],
    "vec-038": [
        (r"Use the unit-vector distance shortcut \(|\hat{a} - \hat{b}| = 2\sin\frac{\theta}{2}\) with \(\theta = \frac{\pi}{3}\).", r"2\sin\!\left(\frac{\pi/3}{2}\right) = 2\sin\frac{\pi}{6}"),
        (r"Substitute \(\sin\frac{\pi}{6} = \frac{1}{2}\).", r"2\cdot\frac{1}{2} = 1"),
        (r"Geometric check: two unit vectors at \(60^\circ\) form an equilateral triangle, so the third side has length \(1\)!", r"1 \quad \checkmark"),
    ],
    "vec-042": [
        (r"The magnitude of the cross product is \(|\vec{a} \times \vec{b}| = |\vec{a}|\,|\vec{b}|\sin\theta\).", r"|\vec{a} \times \vec{b}| = (3)(4)\sin 60^\circ"),
        (r"Substitute \(\sin 60^\circ = \frac{\sqrt{3}}{2}\).", r"12 \times \frac{\sqrt{3}}{2}"),
        (r"Simplify \(\frac{12}{2} = 6\).", r"6\sqrt{3}"),
    ],
    "vec-043": [
        (r"Distribute the cross product carefully, keeping the left-to-right ORDER (cross product is NOT commutative!).", r"\vec{a}\times\vec{a} + \vec{a}\times\vec{b} - \vec{b}\times\vec{a} - \vec{b}\times\vec{b}"),
        (r"Any vector crossed with itself is \(\vec{0}\), so \(\vec{a}\times\vec{a} = \vec{0}\) and \(\vec{b}\times\vec{b} = \vec{0}\).", r"\vec{a}\times\vec{b} - \vec{b}\times\vec{a}"),
        (r"Use anti-commutativity \(\vec{b}\times\vec{a} = -(\vec{a}\times\vec{b})\).", r"\vec{a}\times\vec{b} - (-\vec{a}\times\vec{b}) = 2(\vec{a}\times\vec{b})"),
    ],
    "vec-044": [
        (r"Two nonzero vectors have cross product \(\vec{0}\) if and only if they are parallel (proportional components).", r"\frac{1}{2} = \frac{\lambda}{6} = \frac{\mu}{27}"),
        (r"Solve for \(\lambda\) from \(\frac{\lambda}{6} = \frac{1}{2}\).", r"\lambda = \frac{6}{2} = 3"),
        (r"Solve for \(\mu\) from \(\frac{\mu}{27} = \frac{1}{2}\).", r"\mu = \frac{27}{2}"),
    ],
    "vec-045": [
        (r"Distribute \(\hat{i}\times\) across both terms inside the parentheses (keep order!).", r"\hat{i}\times\hat{j} + \hat{i}\times\hat{k}"),
        (r"Follow the cyclic rule \(\hat{i}\to\hat{j}\to\hat{k}\to\hat{i}\): forward is \(+\), backward is \(-\).", r"\hat{i}\times\hat{j} = \hat{k},\qquad \hat{i}\times\hat{k} = -\hat{j}"),
        (r"Combine the two terms.", r"\hat{k} - \hat{j}"),
    ],
    "vec-046": [
        (r"Write the \(3 \times 3\) determinant with \(\hat{i}, \hat{j}, \hat{k}\) on row 1, \(\vec{a}\) on row 2, and \(\vec{b}\) on row 3.", r"\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -1 \\ 1 & -1 & 2 \end{vmatrix}"),
        (r"Expand along row 1 (remember the middle \(\hat{j}\) term gets a MINUS sign!).", r"\hat{i}\bigl((1)(2) - (-1)(-1)\bigr) - \hat{j}\bigl((2)(2) - (-1)(1)\bigr) + \hat{k}\bigl((2)(-1) - (1)(1)\bigr)"),
        (r"Compute each \(2 \times 2\) minor carefully.", r"\hat{i}(2 - 1) - \hat{j}(4 + 1) + \hat{k}(-2 - 1) = \hat{i} - 5\hat{j} - 3\hat{k}"),
    ],
    "vec-047": [
        (r"Since \(\vec{a}\times\vec{b}\) is a unit vector, its magnitude equals \(1\).", r"|\vec{a}\times\vec{b}| = 1"),
        (r"Plug into \(\sin\theta = \frac{|\vec{a}\times\vec{b}|}{|\vec{a}|\,|\vec{b}|}\).", r"\sin\theta = \frac{1}{3\cdot\frac{\sqrt{2}}{3}} = \frac{1}{\sqrt{2}}"),
        (r"Take the acute angle whose sine is \(\frac{1}{\sqrt{2}}\).", r"\theta = \frac{\pi}{4}"),
    ],
    "vec-048": [
        (r"Use Lagrange's identity, which links cross product, dot product, and magnitudes (from \(\sin^2\theta + \cos^2\theta = 1\)).", r"|\vec{a}\times\vec{b}|^2 + (\vec{a}\cdot\vec{b})^2 = |\vec{a}|^2\,|\vec{b}|^2"),
        (r"Substitute \(|\vec{a}| = 2,\ |\vec{b}| = 5,\ |\vec{a}\times\vec{b}| = 8\).", r"8^2 + (\vec{a}\cdot\vec{b})^2 = 2^2\cdot 5^2 \implies 64 + (\vec{a}\cdot\vec{b})^2 = 100"),
        (r"Solve for \((\vec{a}\cdot\vec{b})^2\) and take BOTH square roots (dot product can be positive or negative!).", r"(\vec{a}\cdot\vec{b})^2 = 36 \implies \vec{a}\cdot\vec{b} = \pm 6"),
    ],
    "vec-049": [
        (r"The cross product \(\vec{n} = \vec{a}\times\vec{b}\) is automatically perpendicular to both \(\vec{a}\) and \(\vec{b}\).", r"\vec{a}\times\vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{vmatrix} = (3 - 2)\hat{i} - (3 - 1)\hat{j} + (2 - 1)\hat{k} = \hat{i} - 2\hat{j} + \hat{k}"),
        (r"Find the magnitude of \(\vec{n}\).", r"|\vec{n}| = \sqrt{1^2 + (-2)^2 + 1^2} = \sqrt{1 + 4 + 1} = \sqrt{6}"),
        (r"Divide by \(|\vec{n}|\) and include \(\pm\) because there are TWO opposite perpendicular unit vectors (up and down).", r"\pm\frac{1}{\sqrt{6}}(\hat{i} - 2\hat{j} + \hat{k})"),
    ],
    "vec-050": [
        (r"Compute the cross product \(\vec{a}\times\vec{b}\) of the two adjacent side vectors.", r"\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 1 & 4 \\ 1 & -1 & 1 \end{vmatrix} = (1 + 4)\hat{i} - (3 - 4)\hat{j} + (-3 - 1)\hat{k} = 5\hat{i} + \hat{j} - 4\hat{k}"),
        (r"The area of a parallelogram is simply the magnitude \(|\vec{a}\times\vec{b}|\).", r"\text{Area} = \sqrt{5^2 + 1^2 + (-4)^2} = \sqrt{25 + 1 + 16}"),
        (r"Add the squares under the root.", r"\sqrt{42}\text{ sq units}"),
    ],
    "vec-051": [
        (r"Form two side vectors starting from vertex \(A(1, 1, 1)\).", r"\overrightarrow{AB} = (0, 1, 2) = \hat{j} + 2\hat{k},\qquad \overrightarrow{AC} = (1, 2, 0) = \hat{i} + 2\hat{j}"),
        (r"Compute their cross product \(\overrightarrow{AB}\times\overrightarrow{AC}\).", r"\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 1 & 2 \\ 1 & 2 & 0 \end{vmatrix} = (0 - 4)\hat{i} - (0 - 2)\hat{j} + (0 - 1)\hat{k} = -4\hat{i} + 2\hat{j} - \hat{k}"),
        (r"Find its magnitude: \(\sqrt{(-4)^2 + 2^2 + (-1)^2} = \sqrt{16 + 4 + 1} = \sqrt{21}\).", r"|\overrightarrow{AB}\times\overrightarrow{AC}| = \sqrt{21}"),
        (r"A triangle is HALF a parallelogram, so multiply by \(\frac{1}{2}\).", r"\frac{\sqrt{21}}{2}\text{ sq units}"),
    ],
    "vec-052": [
        (r"When given DIAGONALS (not sides!), the parallelogram area formula has a \(\frac{1}{2}\) in front: \(\text{Area} = \frac{1}{2}|\vec{d}_1\times\vec{d}_2|\).", r"\vec{d}_1\times\vec{d}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 1 & -2 \\ 1 & -3 & 4 \end{vmatrix}"),
        (r"Expand the determinant carefully.", r"(4 - 6)\hat{i} - (12 + 2)\hat{j} + (-9 - 1)\hat{k} = -2\hat{i} - 14\hat{j} - 10\hat{k}"),
        (r"Compute the magnitude: \(\sqrt{4 + 196 + 100} = \sqrt{300} = 10\sqrt{3}\).", r"|\vec{d}_1\times\vec{d}_2| = 10\sqrt{3}"),
        (r"Multiply by \(\frac{1}{2}\) to get the area.", r"\frac{1}{2}(10\sqrt{3}) = 5\sqrt{3}\text{ sq units}"),
    ],
    "vec-053": [
        (r"Evaluate each inner cross product using cyclic order \(\hat{i}\to\hat{j}\to\hat{k}\to\hat{i}\).", r"\hat{j}\times\hat{k} = \hat{i},\qquad \hat{i}\times\hat{k} = -\hat{j},\qquad \hat{i}\times\hat{j} = \hat{k}"),
        (r"Substitute back and compute each dot product (remember \(\hat{i}\cdot\hat{i} = \hat{j}\cdot\hat{j} = \hat{k}\cdot\hat{k} = 1\)).", r"\hat{i}\cdot\hat{i} + \hat{j}\cdot(-\hat{j}) + \hat{k}\cdot\hat{k} = 1 - 1 + 1"),
        (r"Add the numbers.", r"1"),
    ],
    "vec-054": [
        (r"Start from the left-hand side \(\overline{AB} + \overline{DC}\). Rewrite \(\overline{AB}\) through vertex \(C\) using the triangle law: \(\overline{AB} = \overline{AC} + \overline{CB}\).", r"\overline{AB} + \overline{DC} = (\overline{AC} + \overline{CB}) + \overline{DC}"),
        (r"Group \(\overline{DC} + \overline{CB}\) together (vector addition is commutative and associative).", r"\overline{AC} + (\overline{DC} + \overline{CB})"),
        (r"By the triangle law, \(\overline{DC} + \overline{CB} = \overline{DB}\), which gives the exact right-hand side!", r"\overline{AB} + \overline{DC} = \overline{AC} + \overline{DB}\; (\text{proved})"),
    ],
    "vec-055": [
        (r"Square both sides of \(|\bar{a} + \bar{b}| = |\bar{a} - \bar{b}|\) to remove the square roots.", r"|\bar{a} + \bar{b}|^2 = |\bar{a} - \bar{b}|^2"),
        (r"Expand both sides using the dot-product identities.", r"|\bar{a}|^2 + 2\bar{a}\cdot\bar{b} + |\bar{b}|^2 = |\bar{a}|^2 - 2\bar{a}\cdot\bar{b} + |\bar{b}|^2"),
        (r"Cancel \(|\bar{a}|^2\) and \(|\bar{b}|^2\) from both sides, then collect \(\bar{a}\cdot\bar{b}\) on the left.", r"4\bar{a}\cdot\bar{b} = 0 \implies \bar{a}\cdot\bar{b} = 0"),
        (r"A zero dot product (for nonzero vectors) means \(\cos\theta = 0\), so the vectors are perpendicular.", r"\frac{\pi}{2}\; (90^\circ)"),
    ],
    "vec-056": [
        (r"Write the midpoint position vectors of sides \(AB\), \(BC\), and \(CA\) from the origin \(O\).", r"\overline{OP} = \frac{\overline{OA} + \overline{OB}}{2},\quad \overline{OQ} = \frac{\overline{OB} + \overline{OC}}{2},\quad \overline{OR} = \frac{\overline{OC} + \overline{OA}}{2}"),
        (r"Add all three equations together.", r"\overline{OP} + \overline{OQ} + \overline{OR} = \frac{2\overline{OA} + 2\overline{OB} + 2\overline{OC}}{2}"),
        (r"Factor out \(2\) in the numerator and cancel with \(2\) in the denominator.", r"\overline{OA} + \overline{OB} + \overline{OC} = \overline{OP} + \overline{OQ} + \overline{OR}\; (\text{proved})"),
    ],
    "vec-057": [
        (r"In a parallelogram, the diagonals bisect each other, so \(P\) is the midpoint of BOTH \(AC\) and \(BD\).", r"\overline{OP} = \frac{\overline{OA} + \overline{OC}}{2} \implies \overline{OA} + \overline{OC} = 2\overline{OP}"),
        (r"Do the exact same for diagonal \(BD\).", r"\overline{OP} = \frac{\overline{OB} + \overline{OD}}{2} \implies \overline{OB} + \overline{OD} = 2\overline{OP}"),
        (r"Add both equations together to finish the proof.", r"\overline{OA} + \overline{OB} + \overline{OC} + \overline{OD} = 2\overline{OP} + 2\overline{OP} = 4\overline{OP}\; (\text{proved})"),
    ],
    "vec-058": [
        (r"Find all three side vectors by subtracting position vectors: \(\overline{AB} = B - A,\ \overline{BC} = C - B,\ \overline{CA} = A - C\).", r"\overline{AB} = (2, 1, 2),\quad \overline{BC} = (-1, 1, -4),\quad \overline{CA} = (-1, -2, 2)"),
        (r"Compute all three side lengths using the magnitude formula.", r"|\overline{AB}| = \sqrt{4 + 1 + 4} = 3,\quad |\overline{CA}| = \sqrt{1 + 4 + 4} = 3,\quad |\overline{BC}| = \sqrt{1 + 1 + 16} = 3\sqrt{2}"),
        (r"Because \(|\overline{AB}| = |\overline{CA}| = 3\), the triangle is isosceles. Also check the dot product at vertex \(A\).", r"\overline{AB}\cdot\overline{CA} = (2)(-1) + (1)(-2) + (2)(2) = -2 - 2 + 4 = 0 \implies \angle A = 90^\circ"),
        (r"Confirm Pythagoras too: \(3^2 + 3^2 = 18 = (3\sqrt{2})^2\).", r"|\overline{AB}| = |\overline{CA}| = 3,\; |\overline{BC}| = 3\sqrt{2},\; \angle A = 90^\circ\; (\text{proved})"),
    ],
    "vec-059": [
        (r"To prove two vectors are parallel, show their cross product equals \(\bar{0}\). Expand \((\bar{a} - \bar{d})\times(\bar{b} - \bar{c})\).", r"\bar{a}\times\bar{b} - \bar{a}\times\bar{c} - \bar{d}\times\bar{b} + \bar{d}\times\bar{c}"),
        (r"Substitute the two given equations: \(\bar{a}\times\bar{b} = \bar{c}\times\bar{d}\) and \(\bar{a}\times\bar{c} = \bar{b}\times\bar{d}\).", r"\bar{c}\times\bar{d} - \bar{b}\times\bar{d} - \bar{d}\times\bar{b} + \bar{d}\times\bar{c}"),
        (r"Use anti-commutativity (\(\bar{d}\times\bar{c} = -\bar{c}\times\bar{d}\) and \(-\bar{d}\times\bar{b} = +\bar{b}\times\bar{d}\)): every single pair cancels!", r"(\bar{c}\times\bar{d} - \bar{c}\times\bar{d}) + (-\bar{b}\times\bar{d} + \bar{b}\times\bar{d}) = \bar{0}"),
        (r"Zero cross product proves the two difference vectors are parallel.", r"(\bar{a} - \bar{d}) \parallel (\bar{b} - \bar{c})\; (\text{proved})"),
    ],
    "vec-060": [
        (r"Compute the LHS first: add \(\vec{b} + \vec{c} = (1 + 2)\hat{j} + (1 - 1)\hat{k} = 3\hat{j}\).", r"\text{LHS} = \hat{i}\times(3\hat{j}) = 3(\hat{i}\times\hat{j}) = 3\hat{k}"),
        (r"Compute the first RHS term: \(\vec{a}\times\vec{b} = \hat{i}\times(\hat{j} + \hat{k})\).", r"\hat{i}\times\hat{j} + \hat{i}\times\hat{k} = \hat{k} - \hat{j}"),
        (r"Compute the second RHS term: \(\vec{a}\times\vec{c} = \hat{i}\times(2\hat{j} - \hat{k})\).", r"2\hat{k} + \hat{j}"),
        (r"Add both RHS terms: \(-\hat{j}\) and \(+\hat{j}\) cancel, leaving \(3\hat{k} = \text{LHS}\)!", r"3\hat{k} = 3\hat{k}\; (\text{verified})"),
    ],
    "vec-061": [
        (r"Any vector \(\vec{d}\) perpendicular to BOTH \(\vec{a}\) and \(\vec{b}\) must be a scalar multiple of their cross product: \(\vec{d} = \lambda(\vec{a}\times\vec{b})\).", r"\vec{a}\times\vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 4 & 2 \\ 3 & -2 & 7 \end{vmatrix} = (28 + 4)\hat{i} - (7 - 6)\hat{j} + (-2 - 12)\hat{k} = 32\hat{i} - \hat{j} - 14\hat{k}"),
        (r"Plug \(\vec{d} = \lambda(32\hat{i} - \hat{j} - 14\hat{k})\) into the condition \(\vec{c}\cdot\vec{d} = 15\).", r"\lambda\bigl[(2)(32) + (-1)(-1) + (4)(-14)\bigr] = 15 \implies \lambda(64 + 1 - 56) = 15"),
        (r"Solve for \(\lambda\): \(9\lambda = 15 \implies \lambda = \frac{15}{9} = \frac{5}{3}\).", r"\lambda = \frac{5}{3}"),
        (r"Multiply \(\vec{a}\times\vec{b}\) by \(\frac{5}{3}\) to get \(\vec{d}\).", r"\frac{1}{3}(160\hat{i} - 5\hat{j} - 70\hat{k})"),
    ],
    "vec-imp-001": [
        (r"Let the equal magnitude be \(k = |\vec{a}| = |\vec{b}| = |\vec{c}|\). Because they are mutually perpendicular, \(\vec{a}\cdot\vec{b} = \vec{b}\cdot\vec{c} = \vec{c}\cdot\vec{a} = 0\).", r"|\vec{a} + \vec{b} + \vec{c}|^2 = k^2 + k^2 + k^2 + 0 = 3k^2 \implies |\vec{a} + \vec{b} + \vec{c}| = k\sqrt{3}"),
        (r"Compute the dot product of \((\vec{a} + \vec{b} + \vec{c})\) with \(\vec{a}\) (the other dot products vanish!).", r"(\vec{a} + \vec{b} + \vec{c})\cdot\vec{a} = |\vec{a}|^2 + 0 + 0 = k^2"),
        (r"Find \(\cos\theta_1\) using the angle formula (the exact same result holds for \(\vec{b}\) and \(\vec{c}\) by symmetry).", r"\cos\theta_1 = \frac{k^2}{(k\sqrt{3})(k)} = \frac{1}{\sqrt{3}}"),
        (r"Conclude all three inclination angles are equal.", r"\theta_1 = \theta_2 = \theta_3 = \cos^{-1}\!\left(\frac{1}{\sqrt{3}}\right)"),
    ],
    "vec-imp-002": [
        (r"Expand the left-hand side using distributivity of the dot product.", r"(\vec{a} + \vec{b})\cdot(\vec{a} + \vec{b}) = \vec{a}\cdot\vec{a} + 2\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{b} = |\vec{a}|^2 + 2\vec{a}\cdot\vec{b} + |\vec{b}|^2"),
        (r"Set this equal to the right-hand side \(|\vec{a}|^2 + |\vec{b}|^2\) and cancel both squared magnitudes.", r"2\vec{a}\cdot\vec{b} = 0 \iff \vec{a}\cdot\vec{b} = 0"),
        (r"For nonzero vectors, \(\vec{a}\cdot\vec{b} = 0\) if and only if they are perpendicular (angle \(90^\circ\)).", r"\vec{a} \perp \vec{b}\ (\text{since } 2\vec{a}\cdot\vec{b} = 0)"),
    ],
    "vec-imp-003": [
        (r"Compute the displacement vectors \(\overrightarrow{AB} = B - A\) and \(\overrightarrow{BC} = C - B\).", r"\overrightarrow{AB} = (3, -1, -2) = 3\hat{i} - \hat{j} - 2\hat{k},\qquad \overrightarrow{BC} = (6, -2, -4) = 6\hat{i} - 2\hat{j} - 4\hat{k}"),
        (r"Notice every component of \(\overrightarrow{BC}\) is exactly double the matching component of \(\overrightarrow{AB}\).", r"\overrightarrow{BC} = 2\overrightarrow{AB}"),
        (r"Since the two vectors are parallel AND share the common point \(B\), all three points lie on the same straight line.", r"\text{Collinear, since } \vec{BC} = 2\vec{AB}\ (B \text{ lies between } A \text{ and } C)"),
    ],
    "vec-imp-004": [
        (r"Compute the vectors \(\overrightarrow{AB} = B - A\) and \(\overrightarrow{BC} = C - B\).", r"\overrightarrow{AB} = (4, 2, 6),\qquad \overrightarrow{BC} = (6, 3, 9)"),
        (r"Compare ratios of corresponding components: \(\frac{6}{4} = \frac{3}{2}\), \(\frac{3}{2} = \frac{3}{2}\), \(\frac{9}{6} = \frac{3}{2}\).", r"\overrightarrow{BC} = \frac{3}{2}\overrightarrow{AB}"),
        (r"Because they are parallel and share point \(B\), \(A,\ B,\ C\) are collinear. Their length ratio matches the scalar factor \(|\overrightarrow{AB}| : |\overrightarrow{BC}| = 1 : \frac{3}{2} = 2 : 3\).", r"\text{Collinear, with } |\vec{AB}| : |\vec{BC}| = 2 : 3"),
    ],
    "vec-imp-005": [
        (r"Compute the magnitudes squared of \(\vec{a}\) and \(\vec{b}\).", r"|\vec{a}|^2 = 5^2 + (-1)^2 + (-3)^2 = 25 + 1 + 9 = 35,\qquad |\vec{b}|^2 = 1^2 + 3^2 + (-5)^2 = 1 + 9 + 25 = 35"),
        (r"Use the difference-of-squares dot identity \((\vec{a} + \vec{b})\cdot(\vec{a} - \vec{b}) = |\vec{a}|^2 - |\vec{b}|^2\).", r"35 - 35 = 0"),
        (r"Since the dot product is \(0\), the vectors \(\vec{a} + \vec{b}\) and \(\vec{a} - \vec{b}\) are perpendicular!", r"(\vec{a}+\vec{b})\cdot(\vec{a}-\vec{b}) = 0 \implies \text{perpendicular}"),
    ],
    "vec-imp-006": [
        (r"If a vector is equally inclined to \(OX,\ OY,\ OZ\), then \(\alpha = \beta = \gamma\), so its direction cosines are equal: \(l = m = n\).", r"l = m = n"),
        (r"Plug into the direction-cosine identity \(l^2 + m^2 + n^2 = 1\).", r"l^2 + l^2 + l^2 = 1 \implies 3l^2 = 1 \implies l^2 = \frac{1}{3}"),
        (r"For the POSITIVE axes, the angles are acute, so take the positive square root.", r"\left(\frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right)\ \left(\text{or all negative for } -\frac{1}{\sqrt{3}}\right)"),
    ],
    "vec-imp-007": [
        (r"Compute the three side vectors from the vertices \(A(3,-4,-4),\ B(2,-1,1),\ C(1,-3,-5)\).", r"\overrightarrow{AB} = (-1, 3, 5),\quad \overrightarrow{BC} = (-1, -2, -6),\quad \overrightarrow{CA} = (2, -1, 1)"),
        (r"Find the squared length of each side.", r"|\overrightarrow{AB}|^2 = 1 + 9 + 25 = 35,\quad |\overrightarrow{CA}|^2 = 4 + 1 + 1 = 6,\quad |\overrightarrow{BC}|^2 = 1 + 4 + 36 = 41"),
        (r"Verify Pythagoras: \(35 + 6 = 41\), so \(|\overrightarrow{AB}|^2 + |\overrightarrow{CA}|^2 = |\overrightarrow{BC}|^2\) (and double-check \(\overrightarrow{AB}\cdot\overrightarrow{CA} = -2 - 3 + 5 = 0\)).", r"\text{Right-angled at } A\ (\vec{AB}\cdot\vec{CA} = 0,\ 35 + 6 = 41)"),
    ],
    "vec-imp-008": [
        (r"Compute the magnitude of \(\vec{a} = \hat{i} + 2\hat{j}\).", r"|\vec{a}| = \sqrt{1^2 + 2^2} = \sqrt{5}"),
        (r"Compute the magnitude of \(\vec{b} = 2\hat{i} + \hat{j}\).", r"|\vec{b}| = \sqrt{2^2 + 1^2} = \sqrt{5}"),
        (r"Compare components: \(\vec{a}\) has \(x = 1,\ y = 2\) while \(\vec{b}\) has \(x = 2,\ y = 1\). Equal length alone does NOT make two vectors equal — direction must match too!", r"|\vec{a}| = |\vec{b}| = \sqrt{5},\ \text{but } \vec{a} \ne \vec{b}"),
    ],
}
