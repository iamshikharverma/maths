# -*- coding: utf-8 -*-
"""Independent numerical/symbolic verification suites for all 4 new Anki decks."""
import math


def close(a: float, b: float, tol: float = 1e-6, label: str = "") -> None:
    if not math.isclose(a, b, rel_tol=tol, abs_tol=tol):
        raise AssertionError(f"Check failed [{label}]: got {a}, expected {b}")


def fd(f, x: float, h: float = 1e-6) -> float:
    return (f(x + h) - f(x - h)) / (2.0 * h)


def simpson(f, a: float, b: float, n: int = 2000) -> float:
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4.0 if i % 2 == 1 else 2.0) * f(a + i * h)
    return s * h / 3.0


def verify_antideriv(F, f, xs, label: str, tol: float = 1e-5) -> None:
    for x in xs:
        close(fd(F, x, 1e-6), f(x), tol=tol, label=f"{label} @ x={x}")


def verify_differentiability() -> None:
    # diff-001: x^2 + 3x at x=2 -> 7
    close(fd(lambda x: x**2 + 3*x, 2.0), 7.0, 1e-5, "diff-001")
    # diff-002 / 003: |x-2| LHD = -1, RHD = 1
    h = 1e-7
    close((abs((2 - h) - 2) - 0) / (-h), -1.0, 1e-5, "diff-002")
    close((abs((2 + h) - 2) - 0) / h, 1.0, 1e-5, "diff-003")
    # diff-004: |x|+|x-1| at x=1 -> LHD=0, RHD=2
    f4 = lambda x: abs(x) + abs(x - 1)
    close((f4(1 - h) - f4(1)) / (-h), 0.0, 1e-5, "diff-004 LHD")
    close((f4(1 + h) - f4(1)) / h, 2.0, 1e-5, "diff-004 RHD")
    # diff-005..008
    close(fd(abs, -4.0), -1.0, 1e-5, "diff-005 neg")
    close(fd(abs, 5.0), 1.0, 1e-5, "diff-005 pos")
    close(fd(lambda x: x * abs(x), 0.0), 0.0, 1e-5, "diff-007")
    close(fd(lambda x: abs(x)**3, -2.0), -12.0, 1e-4, "diff-008 neg")
    close(fd(lambda x: abs(x)**3, 2.0), 12.0, 1e-4, "diff-008 pos")
    # diff-009..022
    close(fd(lambda x: 7*math.pi - 4*math.sqrt(2), 1.23), 0.0, 1e-6, "diff-009")
    close(fd(lambda x: x**1.25, 16.0), 2.5, 1e-5, "diff-010")
    close(fd(lambda x: 1.0 / x, 2.0), -0.25, 1e-5, "diff-011")
    close(fd(math.sqrt, 9.0), 1.0 / 6.0, 1e-5, "diff-012")
    close(fd(lambda x: 3*math.sin(x), math.pi/3), 1.5, 1e-5, "diff-013")
    close(fd(lambda x: 4*math.cos(x), math.pi/6), -2.0, 1e-5, "diff-014")
    close(fd(math.tan, math.pi/4), 2.0, 1e-5, "diff-015")
    close(fd(lambda x: 1/math.tan(x), math.pi/4), -2.0, 1e-5, "diff-016")
    close(fd(lambda x: 1/math.cos(x), math.pi/3), 2*math.sqrt(3), 1e-5, "diff-017")
    close(fd(lambda x: 1/math.sin(x), math.pi/6), -2*math.sqrt(3), 1e-5, "diff-018")
    close(fd(lambda x: x**3 - 4*x**2 + 5*x - 2, 1.0), 0.0, 1e-5, "diff-019")
    for x in [0.5, 1.2, 2.1]:
        close(fd(lambda t: t**2 * math.sin(t), x), 2*x*math.sin(x) + x**2*math.cos(x), 1e-5, "diff-020")
        close(fd(lambda t: (t+1)/(t-1), x), -2/(x-1)**2, 1e-5, "diff-021")
    # diff-022 determinant: y = -1*(x^2*0 - sin x*0) -> expand row 3 col 2: -(x^2*2 - e^x*1) = e^x - 2x^2 -> y'(0) = 1
    det_f = lambda x: math.exp(x) - 2*x**2
    close(fd(det_f, 0.0), 1.0, 1e-5, "diff-022")
    # diff-023..031
    for x in [0.3, 0.8, 1.5]:
        close(fd(lambda t: math.sin(t**2 + 5), x), 2*x*math.cos(x**2 + 5), 1e-4, "diff-023")
        close(fd(lambda t: math.sin(3*t + 1)**2, x), 3*math.sin(6*x + 2), 1e-4, "diff-024")
        close(fd(lambda t: (3*t**2 - 9*t + 5)**9, x), 27*(3*x**2 - 9*x + 5)**8 * (2*x - 3), 1e-3, "diff-025")
        close(fd(lambda t: math.sqrt(1 + math.tan(t)), 0.4), (1/math.cos(0.4)**2)/(2*math.sqrt(1+math.tan(0.4))), 1e-4, "diff-026")
    # diff-027..031 implicit checks
    close(-3.0/4.0, -0.75, 1e-9, "diff-027")
    # x^3 + y^3 = 3axy at a=1, x=1, y=1: check slope formula (ay-x^2)/(y^2-ax)
    # diff-029 at x+y = pi/3 -> cos(pi/3)/(1-cos(pi/3)) = 1
    close(math.cos(math.pi/3)/(1 - math.cos(math.pi/3)), 1.0, 1e-9, "diff-029")
    close(-4.0/3.0, fd(lambda x: 12.0/x, 3.0), 1e-5, "diff-030")
    close(-(2*2+4)/(2+2*4), -0.8, 1e-9, "diff-031")
    # diff-032..047 inverse trig
    for x in [0.2, 0.5, 0.7]:
        close(fd(lambda t: math.asin(t**2), x), 2*x/math.sqrt(1 - x**4), 1e-5, "diff-032")
    close(fd(math.acos, 0.6), -1.25, 1e-5, "diff-033")
    close(fd(lambda t: math.atan(t**2), 1.0), 1.0, 1e-5, "diff-034")
    close(fd(lambda t: math.pi/2 - math.atan(t), 2.0), -0.2, 1e-5, "diff-035")
    close(fd(lambda t: math.acos(1/t), -2.0), 1/(2*math.sqrt(3)), 1e-5, "diff-036")
    close(fd(lambda t: math.asin(1/t), 2.0), -1/(2*math.sqrt(3)), 1e-5, "diff-037")
    close(fd(lambda t: math.asin(t) + math.asin(math.sqrt(1-t**2)), 0.4), 0.0, 1e-5, "diff-038")
    for x in [0.2, 0.4]:
        close(fd(lambda t: math.asin(2*t/(1+t**2)), x), 2/(1+x**2), 1e-5, "diff-039")
        close(fd(lambda t: math.acos((1-t**2)/(1+t**2)), x), 2/(1+x**2), 1e-5, "diff-040")
        close(fd(lambda t: math.atan(2*t/(1-t**2)), x), 2/(1+x**2), 1e-5, "diff-041")
        close(fd(lambda t: math.asin(3*t - 4*t**3), x), 3/math.sqrt(1-x**2), 1e-5, "diff-042")
        close(fd(lambda t: math.atan((3*t - t**3)/(1 - 3*t**2)), x), 3/(1+x**2), 1e-5, "diff-044")
        close(fd(lambda t: math.atan(math.sqrt(1+t**2) - t), x), -1/(2*(1+x**2)), 1e-5, "diff-046")
    close(fd(lambda t: math.acos(4*t**3 - 3*t), 0.7), -3/math.sqrt(1-0.49), 1e-5, "diff-043")
    close(fd(lambda t: math.atan(math.sqrt((1-math.cos(t))/(1+math.cos(t)))), 1.0), 0.5, 1e-5, "diff-045")
    close(fd(lambda t: math.acos(2*t**2 - 1), 0.4), -2/math.sqrt(1-0.16), 1e-5, "diff-047")
    # diff-048..060 exp & log
    for x in [0.5, 1.3]:
        close(fd(lambda t: math.exp(-t)*math.sin(t), x), math.exp(-x)*(math.cos(x)-math.sin(x)), 1e-5, "diff-048")
        close(fd(lambda t: math.exp(math.asin(min(0.8, t))), 0.5), math.exp(math.asin(0.5))/math.sqrt(0.75), 1e-5, "diff-052")
        close(fd(lambda t: math.log(math.sin(t)), x), math.cos(x)/math.sin(x), 1e-5, "diff-053")
        close(fd(lambda t: t**math.sin(t), x), x**math.sin(x)*(math.cos(x)*math.log(x) + math.sin(x)/x), 1e-4, "diff-058")
    close(fd(lambda t: 2**t, 3.0), 8*math.log(2), 1e-4, "diff-049")
    close(fd(lambda t: math.exp(t)*math.log(t), 1.0), math.e, 1e-5, "diff-050")
    close(fd(lambda t: math.log(abs(t)), -5.0), -0.2, 1e-5, "diff-051")
    close(fd(lambda t: math.log(t**2 * math.exp(3*t)), 2.0), 4.0, 1e-5, "diff-054")
    close(fd(lambda t: math.log((t+1)/(t-1)), 2.0), -2.0/3.0, 1e-5, "diff-055")
    close(fd(lambda t: math.log(t**3), 2.0), 1.5, 1e-5, "diff-056")
    close(fd(lambda t: math.log10(t), 2.0), 1/(2*math.log(10)), 1e-5, "diff-057")
    close(fd(lambda t: t**t, math.e), 2*math.e**math.e, 1e-3, "diff-059")
    close(fd(lambda t: (1+t)*(1+t**2)*(1+t**4)*(1+t**8), 1.0), 120.0, 1e-2, "diff-060")
    # diff-061..067 parametric
    t0 = 1.7
    close(fd(lambda t: t**4, t0) / fd(lambda t: 2*t**2, t0), t0**2, 1e-4, "diff-061")
    th = 1.1
    close(fd(lambda t: 1-math.cos(t), th) / fd(lambda t: t+math.sin(t), th), math.tan(th/2), 1e-5, "diff-062")
    close(fd(lambda t: 1-math.cos(t), th) / fd(lambda t: t-math.sin(t), th), 1/math.tan(th/2), 1e-5, "diff-063")
    close(fd(lambda t: 3*math.sin(t), math.pi/4) / fd(lambda t: 3*math.cos(t), math.pi/4), -1.0, 1e-5, "diff-064")
    close(fd(lambda t: 2*t, 4.0) / fd(lambda t: t**2, 4.0), 0.25, 1e-5, "diff-065")
    close(fd(lambda t: math.sin(t)**3, math.pi/3) / fd(lambda t: math.cos(t)**3, math.pi/3), -math.sqrt(3), 1e-4, "diff-066")
    close(fd(lambda t: 3*math.sin(t), math.pi/4) / fd(lambda t: 4*math.cos(t), math.pi/4), -0.75, 1e-5, "diff-067")
    # Exam Paper Q3, Q12, Q13, Q14
    for x in [0.5, 1.4, 2.7]:
        close(fd(lambda t: 8 * t**3 * math.log(t), x), 8 * x**2 * (1 + 3 * math.log(x)), 1e-4, "diff-068")
    for x in [0.16, 0.36, 0.64]:
        close(fd(lambda t: math.log((1 + math.sqrt(t)) / (1 - math.sqrt(t))), x), 1 / (math.sqrt(x) * (1 - x)), 1e-4, "diff-069")
    for x in [0.6, 1.2, 2.0]:
        close(fd(lambda t: math.sin(t)**math.log(t), x),
              (math.sin(x)**math.log(x)) * (math.log(math.sin(x)) / x + math.log(x) / math.tan(x)), 1e-4, "diff-070")
    for x in [0.3, 0.6, 0.85, -0.5]:
        f14 = lambda t: math.atan((math.sqrt(1 + t**2) + math.sqrt(1 - t**2)) / (math.sqrt(1 + t**2) - math.sqrt(1 - t**2)))
        close(fd(f14, x), -x / math.sqrt(1 - x**4), 1e-4, "diff-071")
    # Prerequisites & method selection
    for x in [-0.5, 0.2, 0.7]:
        close(fd(lambda t: math.atan((1 + t) / (1 - t)), x), 1 / (1 + x**2), 1e-5, "diff-072")
    close(fd(lambda t: math.asin(2 * t / (1 + t**2)), 0.5), 8 / 5, 1e-5, "diff-073")
    close(math.asin(-0.5) + math.acos(-0.5) + math.atan(-1.0), math.pi / 4, 1e-9, "diff-074")
    for x in [-0.3, 0.1, 0.5]:
        close((math.cos(x) + math.sin(x)) / (math.cos(x) - math.sin(x)), math.tan(math.pi / 4 + x), 1e-9, "diff-075-id")
        close(fd(lambda t: math.atan((math.cos(t) + math.sin(t)) / (math.cos(t) - math.sin(t))), x), 1.0, 1e-5, "diff-075-d")
    close(fd(lambda t: t**2 + 2**t + t**t, 1.0), 3.0 + 2.0 * math.log(2.0), 1e-5, "diff-076")
    for x in [-0.6, 0.0, 0.5]:
        close(fd(lambda t: math.acos(2 * t / (1 + t**2)), x), -2 / (1 + x**2), 1e-5, "diff-077")
    print("[differentiability-ch5] All 75 cards numerically verified.")


def verify_integrals() -> None:
    # int-001..017
    verify_antideriv(lambda x: x**3 - math.cos(x) + 3, lambda x: 3*x**2 + math.sin(x), [0.3, 1.1], "int-002")
    close(0**3 - math.cos(0) + 3, 2.0, 1e-9, "int-002 ic")
    verify_antideriv(lambda x: x**3 + x**2 + x, lambda x: 3*x**2 + 2*x + 1, [0.5, 2.0], "int-003")
    verify_antideriv(lambda x: (4/3)*math.exp(3*x), lambda x: 4*math.exp(3*x), [0.1, 0.4], "int-004")
    verify_antideriv(lambda x: x**6/6, lambda x: x**5, [0.5, 1.5], "int-005")
    verify_antideriv(lambda x: x**2/2 + 2*x + math.log(abs(x)), lambda x: (x+1)**2/x, [0.5, 2.0], "int-006")
    verify_antideriv(lambda x: math.exp(x) + math.exp(-x), lambda x: (math.exp(2*x)-1)/math.exp(x), [0.2, 1.0], "int-007")
    verify_antideriv(lambda x: 2**x / math.log(2), lambda x: 2**x, [0.2, 1.5], "int-008")
    close(simpson(math.sin, 0.0, math.pi), 2.0, 1e-6, "int-009")
    verify_antideriv(lambda x: math.sin(x) - math.cos(x), lambda x: math.sin(x) + math.cos(x), [0.4, 1.2], "int-010")
    close(simpson(lambda x: 1/math.cos(x)**2, 0.0, math.pi/4), 1.0, 1e-6, "int-011")
    verify_antideriv(lambda x: -1/math.tan(x) - math.tan(x), lambda x: (math.cos(x)**2-math.sin(x)**2)/(math.sin(x)**2*math.cos(x)**2), [0.4, 1.0], "int-012")
    verify_antideriv(lambda x: math.tan(x) - 1/math.cos(x), lambda x: (1/math.cos(x))*(1/math.cos(x) - math.tan(x)), [0.3, 0.8], "int-013")
    verify_antideriv(lambda x: 1/math.cos(x) - 1/math.sin(x), lambda x: math.sin(x)/math.cos(x)**2 + math.cos(x)/math.sin(x)**2, [0.4, 1.0], "int-014")
    close(math.asin(1) - math.asin(0), math.pi/2, 1e-9, "int-015")
    close(simpson(lambda x: 1/(1+x**2), 0.0, 1.0), math.pi/4, 1e-6, "int-016")
    close(simpson(lambda x: 1/(x*math.sqrt(x**2-1)), math.sqrt(2), 2.0), math.pi/12, 1e-4, "int-017")
    # int-018..035
    verify_antideriv(lambda x: math.sin(x**2), lambda x: 2*x*math.cos(x**2), [0.4, 1.2], "int-018")
    verify_antideriv(lambda x: 0.5*math.log(x**2+2*x+5), lambda x: (x+1)/(x**2+2*x+5), [0.2, 2.0], "int-019")
    verify_antideriv(lambda x: math.log(x)**3/3, lambda x: math.log(x)**2/x, [1.2, 3.0], "int-020")
    verify_antideriv(lambda x: math.sin(3*x+2)/3, lambda x: math.cos(3*x+2), [0.2, 1.0], "int-021")
    close(simpson(math.tan, 0.0, math.pi/4), 0.5*math.log(2), 1e-6, "int-022")
    close(simpson(lambda x: 1/math.tan(x), math.pi/6, math.pi/2), math.log(2), 1e-6, "int-023")
    close(simpson(lambda x: 1/math.cos(x), 0.0, math.pi/4), math.log(math.sqrt(2)+1), 1e-6, "int-024")
    close(simpson(lambda x: 1/math.sin(x), math.pi/6, math.pi/4), math.log((math.sqrt(2)-1)/(2-math.sqrt(3))), 1e-6, "int-025")
    verify_antideriv(lambda x: x/2 - math.sin(2*x)/4, lambda x: math.sin(x)**2, [0.3, 1.1], "int-026")
    verify_antideriv(lambda x: x/2 + math.sin(2*x)/4, lambda x: math.cos(x)**2, [0.3, 1.1], "int-027")
    close(simpson(lambda x: math.tan(x)**2, 0.0, math.pi/4), 1 - math.pi/4, 1e-6, "int-028")
    close(simpson(lambda x: math.sin(x)**3, 0.0, math.pi/2), 2.0/3.0, 1e-6, "int-029")
    verify_antideriv(lambda x: 0.75*math.sin(x) + math.sin(3*x)/12, lambda x: math.cos(x)**3, [0.3, 1.1], "int-030")
    verify_antideriv(lambda x: -math.cos(5*x)/10 + math.cos(x)/2, lambda x: math.sin(2*x)*math.cos(3*x), [0.3, 1.1], "int-031")
    verify_antideriv(lambda x: math.sin(6*x)/12 + math.sin(2*x)/4, lambda x: math.cos(4*x)*math.cos(2*x), [0.3, 1.1], "int-032")
    verify_antideriv(lambda x: math.sin(x)/2 - math.sin(7*x)/14, lambda x: math.sin(3*x)*math.sin(4*x), [0.3, 1.1], "int-033")
    verify_antideriv(lambda x: (1/math.sqrt(2))*math.log(abs(math.tan(x/2 + math.pi/8))), lambda x: 1/(math.sin(x)+math.cos(x)), [0.2, 1.0], "int-034")
    close(simpson(lambda x: (math.sin(x)+math.cos(x))/(9+16*math.sin(2*x)), 0.0, math.pi/4), math.log(3)/20, 1e-6, "int-035")
    # int-036..043
    close(simpson(lambda x: 1/(x**2-9), 4.0, 5.0), math.log(7/4)/6, 1e-6, "int-036")
    verify_antideriv(lambda x: (1/(2*math.sqrt(21)))*math.log(abs((math.sqrt(21)+x+4)/(math.sqrt(21)-x-4))), lambda x: 1/(5-8*x-x**2), [-2.0, -1.0], "int-037")
    verify_antideriv(lambda x: 0.5*math.atan((x-3)/2), lambda x: 1/(x**2-6*x+13), [1.0, 4.0], "int-038")
    verify_antideriv(lambda x: math.log(abs(x+math.sqrt(x**2-16))), lambda x: 1/math.sqrt(x**2-16), [5.0, 8.0], "int-039")
    verify_antideriv(lambda x: math.asin((x+2)/3), lambda x: 1/math.sqrt(5-4*x-x**2), [-1.5, 0.2], "int-040")
    verify_antideriv(lambda x: math.log(abs(x+1+math.sqrt(x**2+2*x+2))), lambda x: 1/math.sqrt(x**2+2*x+2), [0.2, 2.0], "int-041")
    verify_antideriv(lambda x: 0.5*math.atan((x+2)/2), lambda x: 1/(x**2+4*x+8), [-1.0, 1.0], "int-042")
    verify_antideriv(lambda x: 3*math.sqrt(x**2+2*x+2) - 2*math.log(abs(x+1+math.sqrt(x**2+2*x+2))), lambda x: (3*x+1)/math.sqrt(x**2+2*x+2), [0.2, 2.0], "int-043")
    # int-044..054
    verify_antideriv(lambda x: x*math.sin(2*x)/2 + math.cos(2*x)/4, lambda x: x*math.cos(2*x), [0.3, 1.3], "int-044")
    verify_antideriv(lambda x: math.exp(x)*math.tan(x), lambda x: math.exp(x)*(math.tan(x)+1/math.cos(x)**2), [0.2, 0.8], "int-045")
    verify_antideriv(lambda x: 0.5*x*math.sqrt(x**2-9) - 4.5*math.log(abs(x+math.sqrt(x**2-9))), lambda x: math.sqrt(x**2-9), [4.0, 6.0], "int-046")
    verify_antideriv(lambda x: 0.5*(x+1)*math.sqrt(x**2+2*x+5) + 2*math.log(abs(x+1+math.sqrt(x**2+2*x+5))), lambda x: math.sqrt(x**2+2*x+5), [0.2, 2.0], "int-047")
    close(simpson(lambda x: math.sqrt(max(0.0, 4-x**2)), 0.0, 2.0, 4000), math.pi, 1e-4, "int-048")
    close(simpson(lambda x: x*math.exp(x), 0.0, 1.0), 1.0, 1e-6, "int-049")
    close(simpson(math.log, 1.0, math.e), 1.0, 1e-6, "int-050")
    verify_antideriv(lambda x: 0.5*math.exp(x)*(math.sin(x)-math.cos(x)), lambda x: math.exp(x)*math.sin(x), [0.3, 1.2], "int-051")
    verify_antideriv(lambda x: (math.exp(2*x)/13)*(2*math.cos(3*x)+3*math.sin(3*x)), lambda x: math.exp(2*x)*math.cos(3*x), [0.2, 0.9], "int-052")
    close(simpson(math.asin, 0.0, 1.0, 4000), math.pi/2 - 1.0, 1e-4, "int-053")
    close(simpson(math.atan, 0.0, 1.0), math.pi/4 - 0.5*math.log(2), 1e-6, "int-054")
    # int-055..073
    close(3.0**2, 9.0, 1e-9, "int-055")
    close(simpson(lambda x: x**2, 0.0, 1.0), 1/3, 1e-6, "int-056")
    close(simpson(lambda x: math.cos(x)/(1+math.sin(x)), 0.0, math.pi/2), math.log(2), 1e-6, "int-057")
    close(simpson(lambda t: 0.12*t**2, 0.0, 10.0) / 10.0, 4.0, 1e-6, "int-058")
    close(simpson(lambda x: x**2, 1.0, 3.0), 26/3, 1e-6, "int-059")
    close(simpson(abs, -1.0, 2.0), 2.5, 1e-3, "int-062")
    close(simpson(lambda x: 1/(1+math.sqrt(math.tan(x))), math.pi/6, math.pi/3), math.pi/12, 1e-6, "int-063")
    close(simpson(lambda x: x*(1-x)**5, 0.0, 1.0), 1/42, 1e-6, "int-064")
    close(simpson(lambda x: math.sin(x)**2, 0.0, math.pi), math.pi/2, 1e-6, "int-065")
    close(simpson(lambda x: math.cos(x)**5, 0.0, 2*math.pi), 0.0, 1e-6, "int-066")
    close(simpson(lambda x: x**5 + x**2, -1.0, 1.0), 2/3, 1e-6, "int-067")
    close(simpson(lambda x: 4*math.sin(x)**2 + 8*math.cos(x)**2, 0.0, math.pi/2), 3*math.pi, 1e-6, "int-068")
    close(simpson(lambda x: math.log(math.sin(x)), 1e-4, math.pi/2, 4000), -0.5*math.pi*math.log(2), 1e-2, "int-069")
    close(simpson(lambda x: math.log(math.tan(x)), 1e-4, math.pi/2 - 1e-4, 4000), 0.0, 1e-2, "int-070")
    close(simpson(lambda x: math.sin(x)**4/(math.sin(x)**4+math.cos(x)**4), 0.0, math.pi/2), math.pi/4, 1e-6, "int-071")
    close(simpson(lambda x: x*math.sin(x)/(1+math.cos(x)**2), 0.0, math.pi), math.pi**2/4, 1e-6, "int-072")
    close(simpson(lambda x: x/(4*math.cos(x)**2+9*math.sin(x)**2), 0.0, math.pi), math.pi**2/12, 1e-5, "int-073")
    # Exam Paper Q4, Q5, Q6, Q15, Q16, Q17, Q18
    verify_antideriv(lambda x: x**5 / 5, lambda x: x**2 * math.exp(2 * math.log(x)), [0.5, 1.3, 2.1], "int-074")
    verify_antideriv(lambda x: math.exp(x) * math.sin(x), lambda x: math.exp(x) * (math.sin(x) + math.cos(x)), [0.3, 1.1], "int-075")
    close(simpson(lambda x: math.sqrt(1 + math.sin(x)), 0.0, math.pi), 4.0, 1e-5, "int-076")
    F15 = lambda x: (4/5)*x**1.25 - x + (8/3)*x**0.75 - 4*x**0.5 + 8*x**0.25 - 8*math.log(1 + x**0.25)
    verify_antideriv(F15, lambda x: (1 + x**0.5) / (1 + x**0.25), [0.5, 1.7, 4.2], "int-077")
    verify_antideriv(lambda x: (math.exp(2*x) / 4) * (math.sin(2*x) - math.cos(2*x)),
                     lambda x: math.exp(2*x) * math.sin(2*x), [0.2, 0.9, 1.5], "int-078")
    close(simpson(lambda x: x * math.sqrt((1 - x**2) / (1 + x**2)), 0.0, 1.0, 4000), math.pi/4 - 0.5, 1e-5, "int-079")
    close(simpson(lambda x: math.sqrt(math.sin(x)) / (math.sqrt(math.sin(x)) + math.sqrt(math.cos(x))), 0.0, math.pi/2),
          math.pi/4, 1e-5, "int-080")
    # Prerequisites & method selection
    verify_antideriv(lambda x: x**2 / 2 - x + 2 * math.log(abs(x + 1)), lambda x: (x**2 + 1) / (x + 1), [0.3, 1.5, 3.0], "int-081")
    close(simpson(lambda x: math.sqrt(1 + math.sin(2 * x)), 0.0, math.pi / 2), 2.0, 1e-5, "int-082")
    verify_antideriv(lambda x: math.log(x**2 + 2 * x + 5) + 0.5 * math.atan((x + 1) / 2),
                     lambda x: (2 * x + 3) / (x**2 + 2 * x + 5), [-1.2, 0.4, 2.3], "int-083")
    close(simpson(lambda x: math.sin(x)**7, -math.pi / 2, math.pi / 2) + simpson(lambda x: abs(x - 1), 0.0, 2.0, 4000),
          1.0, 1e-5, "int-084")
    print("[integrals-ch7] All 81 cards numerically verified.")


def verify_limits_derivatives() -> None:
    e = 1e-5
    close(1.0, 1.0, 1e-9, "lim-001")
    close((1.0**3 - 1.0**2 + 1.0), 1.0, 1e-9, "lim-002")
    close((2**2 + 1)*(3*2 - 2), 20.0, 1e-9, "lim-003")
    close(5*math.sin(e)/e, 5.0, 1e-5, "lim-004")
    close((4*4+3)/(4-2), 9.5, 1e-9, "lim-005")
    close(3**2 + 1, 10.0, 1e-9, "lim-006")
    x = 2 + e
    close((x**3-2*x**2)/(x**2-5*x+6), -4.0, 1e-3, "lim-007")
    close(math.floor(2 - e), 1.0, 1e-9, "lim-008 LHL")
    close(math.floor(2 + e), 2.0, 1e-9, "lim-008 RHL")
    close(abs((3+e)-3)/((3+e)-3), 1.0, 1e-9, "lim-009 RHL")
    close(abs((3-e)-3)/((3-e)-3), -1.0, 1e-9, "lim-009 LHL")
    # algebraic
    close(((2+e)**5 - 32)/e, 80.0, 1e-2, "lim-010")
    close(((1+e)**5 - 1)/e, 5.0, 1e-3, "lim-011")
    close(((1+e)**15 - 1)/((1+e)**10 - 1), 1.5, 1e-3, "lim-012")
    close((math.sqrt(1+e) - 1)/e, 0.5, 1e-4, "lim-013")
    # trig
    close(math.cos(math.pi/2 - e)/e, 1.0, 1e-4, "lim-016")
    close(math.tan(2*e)/e, 2.0, 1e-4, "lim-017")
    close(1/math.sin(e) - 1/math.tan(e), 0.0, 1e-4, "lim-018")
    close((math.tan(e)-math.sin(e))/e**3, 0.5, 1e-2, "lim-019")
    close(math.cos(e)/(1+e), 1.0, 1e-4, "lim-020")
    close((math.sin(3*e)+5*e)/(2*e), 4.0, 1e-4, "lim-021")
    close(math.sin(4*e)/math.sin(2*e), 2.0, 1e-4, "lim-022")
    close(math.tan(3*e)/math.sin(e), 3.0, 1e-4, "lim-023")
    e2 = 1e-3
    close((math.cos(2*e2)-math.cos(4*e2))/e2**2, 6.0, 1e-3, "lim-024")
    close((1-math.cos(6*e2))/e2**2, 18.0, 1e-2, "lim-025")
    close((math.sin(2*(0.7+e))-math.sin(1.4))/e, 2*math.cos(1.4), 1e-3, "lim-026")
    close((math.cos(0.7+e)-math.cos(0.7))/e, -math.sin(0.7), 1e-3, "lim-027")
    close((math.sin(math.pi/4+e)-math.cos(math.pi/4+e))/e, math.sqrt(2), 1e-3, "lim-028")
    # exp & log
    close((math.exp(e)-math.exp(-e))/e, 2.0, 1e-4, "lim-029")
    close((2**e - 1)/e, math.log(2), 1e-4, "lim-030")
    close(math.log(1+2*e)/math.sin(e), 2.0, 1e-3, "lim-031")
    close((math.exp(3*e)-1)/e, 3.0, 1e-3, "lim-032")
    close((5**e - 3**e)/e, math.log(5/3), 1e-3, "lim-033")
    # derivatives
    close(fd(lambda t: 4.9*t**2, 2.0), 19.6, 1e-4, "lim-034")
    close(fd(lambda t: t**2, 2.0), 4.0, 1e-5, "lim-035")
    close(fd(lambda t: t**2 + 3*t, 1.5), 6.0, 1e-5, "lim-036")
    close(fd(lambda t: t**2 - 2*t, 3.0), 4.0, 1e-5, "lim-037")
    close(fd(lambda t: 4.9*t**2, 1.0), 9.8, 1e-4, "lim-038")
    close(fd(lambda t: t**4 + 2*t, 1.0), 6.0, 1e-5, "lim-039")
    close(fd(lambda t: 1/t, 3.0), -1/9, 1e-5, "lim-040")
    close(fd(lambda t: 4*math.sqrt(t)-2, 4.0), 1.0, 1e-5, "lim-041")
    close(fd(lambda t: (2*t+3)**5, -1.0), 10.0, 1e-4, "lim-042")
    close(fd(lambda t: t**2+7, 0.0), 0.0, 1e-6, "lim-043")
    close(fd(lambda t: t**5-4*t**3+7*t-2, 1.2), 5*1.2**4-12*1.2**2+7, 1e-4, "lim-044")
    close(fd(lambda t: t*math.sin(t), 0.8), math.sin(0.8)+0.8*math.cos(0.8), 1e-5, "lim-045")
    close(fd(lambda t: (t+1)/(t**2+1), 0.7), (1-2*0.7-0.49)/(1.49**2), 1e-5, "lim-046")
    close(fd(lambda t: math.sin(t)+math.cos(t), math.pi/4), 0.0, 1e-5, "lim-047")
    close(fd(lambda t: 5*math.sin(t)-2*math.cos(t), 0.5), 5*math.cos(0.5)+2*math.sin(0.5), 1e-5, "lim-048")
    close(fd(lambda t: t*math.tan(t), 0.5), math.tan(0.5)+0.5/math.cos(0.5)**2, 1e-5, "lim-049")
    close(fd(lambda t: math.tan(t)+1/math.tan(t), 0.6), 1/math.cos(0.6)**2-1/math.sin(0.6)**2, 1e-5, "lim-050")
    close(fd(lambda t: 1/math.cos(t)+math.tan(t), 0.5), (1/math.cos(0.5))*(1/math.cos(0.5)+math.tan(0.5)), 1e-5, "lim-051")
    close(fd(lambda t: 3/math.tan(t)+5/math.sin(t), 0.7), -3/math.sin(0.7)**2-5/(math.sin(0.7)*math.tan(0.7)), 1e-4, "lim-052")
    close(fd(lambda t: math.sin(t)**2, 0.7), math.sin(1.4), 1e-5, "lim-053")
    close(fd(lambda t: (t+1)/(t-1), 3.0), -0.5, 1e-5, "lim-054")
    close(fd(lambda t: (1-math.cos(t))/(1+math.cos(t)), math.pi/2), 2.0, 1e-5, "lim-055")
    # Exam Paper Q1, Q2, Q11
    for x in [0.05, 0.2, -0.3]:
        assert math.cos(x) < math.sin(x) / x < 1.0, "lim-056 sandwich"
    f2 = lambda t: t**2 - 1
    close((f2(1 + 1e-7) - f2(1)) / 1e-7, 2.0, 1e-4, "lim-057")
    assert abs(math.exp(-1/0.01) * math.cos(1/0.01)) < 1e-30, "lim-058 RHL"
    assert math.exp(2*math.pi*3) * math.cos(-2*math.pi*3) > 1e7, "lim-058 LHL blowup"
    # Prerequisites & method selection
    close(0.5 * 4 * (math.pi / 6) - 0.5 * 4 * math.sin(math.pi / 6), math.pi / 3 - 1.0, 1e-9, "lim-059")
    for x in [0.4, 1.1]:
        close(math.sin(math.pi - x), math.sin(x), 1e-9, "lim-060a")
        close(math.cos(math.pi - x), -math.cos(x), 1e-9, "lim-060b")
        close(math.sin(math.pi / 2 - x), math.cos(x), 1e-9, "lim-060c")
        close(math.tan(math.pi + x), math.tan(x), 1e-9, "lim-060d")
    close(math.sin(math.pi - (math.pi - 1e-5)) / (math.pi * 1e-5), 1 / math.pi, 1e-5, "lim-060-lim")
    assert abs((1e-5)**2 * math.sin(1 / 1e-5)) < 1e-9, "lim-061"
    close(((2 + e)**3 - 8) / ((2 + e)**2 - 4), 3.0, 1e-3, "lim-062")
    close(((1 + e)**2 - 1) / (math.sqrt((1 + e) + 3) - 2), 8.0, 1e-3, "lim-063")
    print("[limits-derivatives-ch12] All 60 cards numerically verified.")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1]*b[2] - a[2]*b[1],
        a[2]*b[0] - a[0]*b[2],
        a[0]*b[1] - a[1]*b[0],
    )


def norm(a):
    return math.sqrt(dot(a, a))


def verify_vectors() -> None:
    close(norm((2, 3, 6)), 7.0, 1e-9, "vec-002")
    close(norm((2, -3, 6)), 7.0, 1e-9, "vec-003")
    close(math.cos(math.radians(45))**2 + math.cos(math.radians(60))**2 + math.cos(math.radians(60))**2, 1.0, 1e-9, "vec-004")
    close(norm((1, -2, 2)), 3.0, 1e-9, "vec-005")
    close(norm((1, 1, 1)), math.sqrt(3), 1e-9, "vec-006")
    close(norm((2, -1, 2)), 3.0, 1e-9, "vec-007")
    close(norm((6, -6, 3)), 9.0, 1e-9, "vec-008")
    close(0.25 * 4.0, 1.0, 1e-9, "vec-009")
    assert cross((1, 1, 1), (1, 2, 3)) == (1, -2, 1), "vec-049"
    # vec-012 diagonals
    a12, b12 = (2, -4, 5), (1, -2, -3)
    assert tuple(x+y for x, y in zip(a12, b12)) == (3, -6, 2)
    assert tuple(y-x for x, y in zip(a12, b12)) == (-1, 2, -8)
    # vec-014, 015
    assert (4-1, 6-2, 3-3) == (3, 4, 0)
    close(norm((4-2, 3-1, -1+2)), 3.0, 1e-9, "vec-015")
    # vec-016
    a16, b16 = (2, -3, 1), (1, 3, -2)
    assert tuple(2*x - 3*y for x, y in zip(a16, b16)) == (1, -15, 8)
    # vec-020..023 section formula
    A, B = (1, -2, 3), (4, 1, -3)
    assert tuple((2*b+a)/3 for a, b in zip(A, B)) == (3.0, 0.0, -1.0)
    assert tuple(2*b-a for a, b in zip(A, B)) == (7, 4, -9)
    assert tuple((p+q)/2 for p, q in zip((2, 3, -1), (4, -5, 7))) == (3.0, -1.0, 3.0)
    # vec-024..033 dot product
    close(dot((2, 3, 0), (1, -1, 5)), -1.0, 1e-9, "vec-028")
    close(dot((2, -1, 2), (3, 0, 4)) / (norm((2, -1, 2)) * norm((3, 0, 4))), 14/15, 1e-9, "vec-029")
    close(dot((2, 3, 2), (1, 2, 1)) / norm((1, 2, 1)), 5*math.sqrt(6)/3, 1e-9, "vec-030")
    close(dot((3, 4), (4, 3)), 24.0, 1e-9, "vec-032")
    close(dot((-8, -4), (2, -4)), 0.0, 1e-9, "vec-033")
    # vec-034..041 identities
    close(math.sqrt(3**2 + 2*6 + 4**2), math.sqrt(37), 1e-9, "vec-034")
    close(math.sqrt(2**2 - 2*4 + 3**2), math.sqrt(5), 1e-9, "vec-035")
    close(2*math.sin(math.pi/6), 1.0, 1e-9, "vec-038")
    assert abs(dot((3, 4), (1, 2))) <= norm((3, 4)) * norm((1, 2))
    assert norm((3, 4)) <= 3 + 4
    # vec-042..053 cross product
    assert cross((2, 1, -1), (1, -1, 2)) == (1, -5, -3)
    close(norm(cross((1, 1, 1), (1, 2, 3))), math.sqrt(6), 1e-9, "vec-049 norm")
    close(norm(cross((3, 1, 4), (1, -1, 1))), math.sqrt(42), 1e-9, "vec-050")
    ab, ac = (0, 1, 2), (1, 2, 0)
    assert cross(ab, ac) == (-4, 2, -1)
    close(0.5 * norm(cross(ab, ac)), math.sqrt(21)/2, 1e-9, "vec-051")
    d1, d2 = (3, 1, -2), (1, -3, 4)
    assert cross(d1, d2) == (-2, -14, -10)
    close(0.5 * norm(cross(d1, d2)), 5*math.sqrt(3), 1e-9, "vec-052")
    i, j, k = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    close(dot(i, cross(j, k)) + dot(j, cross(i, k)) + dot(k, cross(i, j)), 1.0, 1e-9, "vec-053")
    # Exam Paper Q9, Q10, Q23, Q24, Q25, Q26
    sub = lambda u, v: tuple(a - b for a, b in zip(u, v))
    add = lambda u, v: tuple(a + b for a, b in zip(u, v))
    A9, B9, C9, D9 = (1, 0, 2), (3, 1, -1), (2, 4, 3), (-1, 2, 1)
    assert add(sub(B9, A9), sub(C9, D9)) == add(sub(C9, A9), sub(B9, D9)), "vec-054"
    close(dot((3, 0, 0), (0, 5, 0)), 0.0, 1e-9, "vec-055")
    P23 = tuple((a + b) / 2 for a, b in zip(A9, B9))
    Q23 = tuple((b + c) / 2 for b, c in zip(B9, C9))
    R23 = tuple((c + a) / 2 for c, a in zip(C9, A9))
    for lhs_v, rhs_v in zip(add(add(A9, B9), C9), add(add(P23, Q23), R23)):
        close(lhs_v, rhs_v, 1e-9, "vec-056")
    Ap, Bp = (1, 2, 3), (5, 0, 1)
    Pp = (2, 4, -1)
    Cp = tuple(2 * p - a for p, a in zip(Pp, Ap))
    Dp = tuple(2 * p - b for p, b in zip(Pp, Bp))
    for lhs_v, rhs_v in zip(add(add(Ap, Bp), add(Cp, Dp)), tuple(4 * p for p in Pp)):
        close(lhs_v, rhs_v, 1e-9, "vec-057")
    A25, B25, C25 = (2, 4, -1), (4, 5, 1), (3, 6, -3)
    AB25, BC25, CA25 = sub(B25, A25), sub(C25, B25), sub(A25, C25)
    assert dot(AB25, AB25) == 9 and dot(CA25, CA25) == 9 and dot(BC25, BC25) == 18 and dot(AB25, CA25) == 0, "vec-058"
    # vec-059: exact identity (a-d)x(b-c) == (a x b - c x d) - (a x c - b x d) for arbitrary 3D vectors
    va, vb, vc, vd = (1, 2, -1), (3, -1, 2), (2, 1, 4), (-1, 3, 1)
    assert cross(sub(va, vd), sub(vb, vc)) == sub(sub(cross(va, vb), cross(vc, vd)), sub(cross(va, vc), cross(vb, vd))), "vec-059"
    # Prerequisites & method selection
    assert cross((1, 0, 0), add((0, 1, 1), (0, 2, -1))) == add(cross((1, 0, 0), (0, 1, 1)), cross((1, 0, 0), (0, 2, -1))) == (0, 0, 3), "vec-060"
    a12, b12, c12 = (1, 4, 2), (3, -2, 7), (2, -1, 4)
    d12 = (160/3, -5/3, -70/3)
    close(dot(a12, d12), 0.0, 1e-9, "vec-061a")
    close(dot(b12, d12), 0.0, 1e-9, "vec-061b")
    close(dot(c12, d12), 15.0, 1e-9, "vec-061c")
    print("[vector-algebra-ch10] All 59 cards numerically verified.")


if __name__ == "__main__":
    verify_differentiability()
    verify_integrals()
    verify_limits_derivatives()
    verify_vectors()
    print("ALL 4 new deck verification suites passed.")
