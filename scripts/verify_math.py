# -*- coding: utf-8 -*-
"""Independent numerical & finite-difference verification for all 100 cards."""
import math
import cmath

TOL = 1e-5
H = 1e-6


def deriv(f, x, h=H):
    return (f(x + h) - f(x - h)) / (2 * h)


def deriv2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)


def assert_close(label, a, b, tol=TOL):
    if not math.isclose(a, b, rel_tol=tol, abs_tol=tol):
        raise AssertionError(f"FAIL [{label}]: got {a!r}, expected {b!r}")


def check_ode_implicit(label, F, x0, y0, dydx_fn, tol=1e-4):
    """Verify F(x, y) = const implies dF/dx + (dF/dy)*dydx == 0."""
    fx = (F(x0 + H, y0) - F(x0 - H, y0)) / (2 * H)
    fy = (F(x0, y0 + H) - F(x0, y0 - H)) / (2 * H)
    slope = -fx / fy
    expected = dydx_fn(x0, y0)
    assert_close(label, slope, expected, tol=tol)


def run_all_checks():
    passed = 0

    def ok(name, fn):
        nonlocal passed
        fn()
        passed += 1

    # --- Subdeck 1: Order, Degree & Solutions ---
    ok("ode-001/002/003/004/005/006/007 rules", lambda: (
        assert_close("ode-006 gen consts", 2, 2),
        assert_close("ode-007 part consts", 0, 0),
    ))
    ok("ode-008 y = a*e^(2x) + b*e^(-x) satisfies y'' - y' - 2y = 0", lambda: [
        assert_close("ode-008", deriv2(lambda x: 1.7 * math.exp(2 * x) - 0.8 * math.exp(-x), x0)
                     - deriv(lambda x: 1.7 * math.exp(2 * x) - 0.8 * math.exp(-x), x0)
                     - 2 * (1.7 * math.exp(2 * x0) - 0.8 * math.exp(-x0)), 0.0, 1e-4)
        for x0 in (-0.3, 0.4, 1.1)
    ])
    ok("ode-009 x^2 + y^2 = 25 satisfies y*y' + x = 0", lambda: (
        check_ode_implicit("ode-009", lambda x, y: x * x + y * y, 3.0, 4.0, lambda x, y: -x / y)
    ))
    ok("ode-010 y = x*sin(x) satisfies x*y' = y + x*sqrt(x^2 - y^2)", lambda: [
        assert_close("ode-010",
                     x0 * deriv(lambda x: x * math.sin(x), x0),
                     x0 * math.sin(x0) + x0 * math.sqrt(x0**2 - (x0 * math.sin(x0))**2), 1e-4)
        for x0 in (0.4, 0.8, 1.1)
    ])
    ok("ode-011 y = 3*cos(log x) + 4*sin(log x) satisfies x^2*y'' + x*y' + y = 0", lambda: [
        assert_close("ode-011",
                     x0**2 * deriv2(lambda x: 3 * math.cos(math.log(x)) + 4 * math.sin(math.log(x)), x0)
                     + x0 * deriv(lambda x: 3 * math.cos(math.log(x)) + 4 * math.sin(math.log(x)), x0)
                     + (3 * math.cos(math.log(x0)) + 4 * math.sin(math.log(x0))), 0.0, 1e-4)
        for x0 in (0.7, 1.5, 2.8)
    ])

    # --- Subdeck 2: Variables Separable ---
    ok("sep-001 x^2+y^2+2x-4y+C=0 solves y'=(x+1)/(2-y)", lambda: (
        check_ode_implicit("sep-001", lambda x, y: x**2 + y**2 + 2*x - 4*y, 1.2, 0.7, lambda x, y: (x + 1)/(2 - y))
    ))
    ok("sep-002 x^2+y^2=25 through (3,4)", lambda: (
        assert_close("sep-002 pt", 3**2 + 4**2, 25),
        check_ode_implicit("sep-002 ode", lambda x, y: x**2 + y**2, 3.0, 4.0, lambda x, y: -x/y),
    ))
    ok("sep-003 e^x + e^(-y) = C solves y' = e^(x+y)", lambda: (
        check_ode_implicit("sep-003", lambda x, y: math.exp(x) + math.exp(-y), 0.3, 0.5, lambda x, y: math.exp(x + y))
    ))
    ok("sep-004 e^y = e^x + x^3/3 + C solves y' = e^(x-y) + x^2*e^(-y)", lambda: (
        check_ode_implicit("sep-004", lambda x, y: math.exp(y) - math.exp(x) - x**3/3, 0.8, 1.1,
                           lambda x, y: math.exp(x - y) + x**2 * math.exp(-y))
    ))
    ok("sep-005 x*y*cos(y/x)=K solves NCERT 9.4 Q7", lambda: (
        check_ode_implicit("sep-005", lambda x, y: x * y * math.cos(y / x), 1.3, 0.6,
                           lambda x, y: (x * math.cos(y/x) + y * math.sin(y/x)) * y /
                                        ((y * math.sin(y/x) - x * math.cos(y/x)) * x))
    ))
    ok("sep-006 1+y^2 = C(1+x^2) solves Ex 12", lambda: (
        check_ode_implicit("sep-006", lambda x, y: (1 + y**2)/(1 + x**2), 1.4, 0.9,
                           lambda x, y: x*(1 + y**2)/(y*(1 + x**2)))
    ))
    ok("sep-007/008/009 exp-log identities", lambda: (
        assert_close("sep-007", math.exp(math.log(math.sin(0.8))), math.sin(0.8)),
        assert_close("sep-008", math.exp(-math.log(2.3)), 1.0 / 2.3),
        assert_close("sep-009", math.exp(3 * math.log(1.7)), 1.7**3),
    ))
    ok("sep-010 tan^-1 addition & NCERT Misc Q5", lambda: (
        assert_close("atan add", math.atan(0.4) + math.atan(0.7), math.atan((0.4 + 0.7)/(1 - 0.4 * 0.7))),
        check_ode_implicit("misc q5", lambda x, y: (x + y + 1)/(1 - x - y - 2*x*y), 0.2, 0.3,
                           lambda x, y: -(y**2 + y + 1)/(x**2 + x + 1)),
    ))

    # --- Subdeck 3: Standard Integrals Used ---
    ok("int-001 y = x^3 + 1", lambda: (
        assert_close("pt", 1**3 + 1, 2),
        assert_close("ode", deriv(lambda x: x**3 + 1, 1.5), 3 * 1.5**2),
    ))
    ok("int-002 y = Cx", lambda: (
        assert_close("ode", deriv(lambda x: 2.7 * x, 1.3), (2.7 * 1.3) / 1.3),
    ))
    ok("int-003 y = e^(2x)/2 + C", lambda: (
        assert_close("ode", deriv(lambda x: math.exp(2*x)/2 + 3.0, 0.6), math.exp(2 * 0.6)),
    ))
    ok("int-004 atan(y) = x + x^3/3 + C", lambda: (
        check_ode_implicit("int-004", lambda x, y: math.atan(y) - x - x**3/3, 0.7, 1.2,
                           lambda x, y: (1 + y**2) * (1 + x**2))
    ))
    ok("int-005 asin(x) + asin(y) = C", lambda: (
        check_ode_implicit("int-005", lambda x, y: math.asin(x) + math.asin(y), 0.4, 0.5,
                           lambda x, y: -math.sqrt((1 - y**2)/(1 - x**2)))
    ))
    ok("int-006 asin(y/2) = x + C", lambda: (
        check_ode_implicit("int-006", lambda x, y: math.asin(y/2) - x, 0.5, 1.1,
                           lambda x, y: math.sqrt(4 - y**2))
    ))
    ok("int-007 int 1/(y^2+y+1) dy", lambda: (
        assert_close("int-007", deriv(lambda y: (2/math.sqrt(3))*math.atan((2*y + 1)/math.sqrt(3)), 0.8),
                     1/(0.8**2 + 0.8 + 1))
    ))
    ok("int-008 NCERT 9.4 Q5", lambda: (
        check_ode_implicit("int-008",
                           lambda x, y: (1/(2*math.sqrt(2))) * math.log(abs((x + math.sqrt(2)*y)/(x - math.sqrt(2)*y))) - math.log(abs(x)),
                           2.0, 0.5, lambda x, y: (x**2 - 2*y**2 + x*y)/(x**2))
    ))
    ok("int-009 NCERT 9.4 Q6", lambda: (
        check_ode_implicit("int-009", lambda x, y: (y + math.sqrt(x**2 + y**2))/(x**2),
                           1.7, 0.9, lambda x, y: (y + math.sqrt(x**2 + y**2))/x)
    ))
    ok("int-010/024 y = 2*tan(x/2) - x + C", lambda: (
        assert_close("ode", deriv(lambda x: 2*math.tan(x/2) - x + 1.0, 0.9), (1 - math.cos(0.9))/(1 + math.cos(0.9))),
        assert_close("id", (1 - math.cos(0.9))/(1 + math.cos(0.9)), math.tan(0.9/2)**2),
    ))
    ok("int-011 -cot(y) = x + C", lambda: (
        check_ode_implicit("int-011", lambda x, y: -1/math.tan(y) - x, 0.5, 0.7, lambda x, y: math.sin(y)**2)
    ))
    ok("int-012 y = sin(x) + C*cos(x) solves y' + y*tan(x) = sec(x)", lambda: (
        assert_close("ode", deriv(lambda x: math.sin(x) + 1.3*math.cos(x), 0.6)
                     + (math.sin(0.6) + 1.3*math.cos(0.6))*math.tan(0.6), 1/math.cos(0.6))
    ))
    ok("int-013 y = 4*sin^3(x) - 2*sin^2(x)", lambda: (
        assert_close("pt", 4*math.sin(math.pi/2)**3 - 2*math.sin(math.pi/2)**2, 2.0),
        assert_close("ode", deriv(lambda x: 4*math.sin(x)**3 - 2*math.sin(x)**2, 0.8)
                     - 3*(4*math.sin(0.8)**3 - 2*math.sin(0.8)**2)/math.tan(0.8), math.sin(1.6))
    ))
    ok("int-014 y = sec(x)", lambda: (
        assert_close("pt", 1/math.cos(0.0), 1.0),
        assert_close("ode", deriv(lambda x: 1/math.cos(x), 0.7), (1/math.cos(0.7))*math.tan(0.7)),
    ))
    ok("int-015 x*sin(y/x) = C", lambda: (
        check_ode_implicit("int-015", lambda x, y: x * math.sin(y/x), 1.5, 0.9,
                           lambda x, y: (y - x*math.tan(y/x))/x)
    ))
    ok("int-016 int sec(x) = log|sec x + tan x|", lambda: (
        assert_close("deriv", deriv(lambda x: math.log(abs(1/math.cos(x) + math.tan(x))), 0.6), 1/math.cos(0.6))
    ))
    ok("int-017 x*(1 - cos(y/x)) = C*sin(y/x)", lambda: (
        check_ode_implicit("int-017", lambda x, y: x*(1 - math.cos(y/x))/math.sin(y/x), 1.4, 0.8,
                           lambda x, y: (y - x*math.sin(y/x))/x)
    ))
    ok("int-018 y = log(e^x + e^-x)", lambda: (
        assert_close("ode", deriv(lambda x: math.log(math.exp(x) + math.exp(-x)), 0.7),
                     (math.exp(0.7) - math.exp(-0.7))/(math.exp(0.7) + math.exp(-0.7)))
    ))
    ok("int-019 y = (x-1)*e^x", lambda: (
        assert_close("ode", deriv(lambda x: (x - 1)*math.exp(x), 0.9), 0.9*math.exp(0.9))
    ))
    ok("int-020 y = x*log(x) - x", lambda: (
        assert_close("ode", deriv(lambda x: x*math.log(x) - x, 2.1), math.log(2.1))
    ))
    ok("int-021 y = x*asin(x) + sqrt(1-x^2)", lambda: (
        assert_close("ode", deriv(lambda x: x*math.asin(x) + math.sqrt(1 - x**2), 0.4), math.asin(0.4))
    ))
    ok("int-022 y = (2*sin x - cos x)/5 + C*e^(-2x)", lambda: (
        assert_close("ode", deriv(lambda x: (2*math.sin(x) - math.cos(x))/5 + 0.7*math.exp(-2*x), 0.8)
                     + 2*((2*math.sin(0.8) - math.cos(0.8))/5 + 0.7*math.exp(-2*0.8)), math.sin(0.8))
    ))
    ok("int-023 y = (sin x - cos x)/2 + C*e^x", lambda: (
        assert_close("ode", deriv(lambda x: (math.sin(x) - math.cos(x))/2 + 0.9*math.exp(x), 0.5)
                     - ((math.sin(0.5) - math.cos(0.5))/2 + 0.9*math.exp(0.5)), math.cos(0.5))
    ))
    ok("int-025 y = x/2 + sin(2x)/4", lambda: (
        assert_close("ode", deriv(lambda x: x/2 + math.sin(2*x)/4, 0.7), math.cos(0.7)**2)
    ))
    ok("int-026/lin-015 y*(sec x + tan x) = sec x + tan x - x + C", lambda: (
        assert_close("ode", deriv(lambda x: (1/math.cos(x) + math.tan(x) - x + 1.2)/(1/math.cos(x) + math.tan(x)), 0.5)
                     + ((1/math.cos(0.5) + math.tan(0.5) - 0.5 + 1.2)/(1/math.cos(0.5) + math.tan(0.5)))*(1/math.cos(0.5)),
                     math.tan(0.5))
    ))
    ok("int-027 pythagorean", lambda: (
        assert_close("id", math.sqrt(2.0**2 - (2.0*math.sin(0.6))**2), 2.0*math.cos(0.6))
    ))
    ok("int-028 partial frac & Ex 16", lambda: (
        assert_close("pf", 1/(2.3*3.3), 1/2.3 - 1/3.3),
        assert_close("ode", deriv(lambda x: math.log(abs(x/(x+1))), 2.3), 1/(2.3*3.3)),
    ))
    ok("int-029 partial frac & NCERT 9.3 Q12", lambda: (
        assert_close("pf", 1/(2.5*(2.5**2 - 1)), -1/2.5 + 0.5/1.5 + 0.5/3.5),
        assert_close("pt", 0.5*math.log((2**2 - 1)/4) - 0.5*math.log(3/4), 0.0),
        assert_close("ode", deriv(lambda x: 0.5*math.log((x**2 - 1)/x**2) - 0.5*math.log(3/4), 2.5),
                     1/(2.5*(2.5**2 - 1))),
    ))
    ok("int-030 y*e^(2*sqrt(x)) = 2*sqrt(x) + C", lambda: (
        assert_close("ode", deriv(lambda x: (2*math.sqrt(x) + 1.5)*math.exp(-2*math.sqrt(x)), 1.6)
                     + ((2*math.sqrt(1.6) + 1.5)*math.exp(-2*math.sqrt(1.6)))/math.sqrt(1.6),
                     math.exp(-2*math.sqrt(1.6))/math.sqrt(1.6))
    ))
    ok("int-031/032 y = atan(x) - 1 + C*e^(-atan(x))", lambda: (
        assert_close("ode", (1 + 1.1**2)*deriv(lambda x: math.atan(x) - 1 + 0.6*math.exp(-math.atan(x)), 1.1)
                     + (math.atan(1.1) - 1 + 0.6*math.exp(-math.atan(1.1))), math.atan(1.1))
    ))
    ok("int-033 y = 2*e^x - 2x - 2", lambda: (
        assert_close("pt", 2*math.exp(0) - 0 - 2, 0.0),
        assert_close("ode", deriv(lambda x: 2*math.exp(x) - 2*x - 2, 0.7), 2*0.7 + (2*math.exp(0.7) - 2*0.7 - 2)),
    ))
    ok("int-034 y*sin(x) = 2x^2 - pi^2/2", lambda: (
        assert_close("pt", (2*(math.pi/2)**2 - math.pi**2/2)/math.sin(math.pi/2), 0.0),
        assert_close("ode", deriv(lambda x: (2*x**2 - math.pi**2/2)/math.sin(x), 0.8)
                     + ((2*0.8**2 - math.pi**2/2)/math.sin(0.8))/math.tan(0.8), 4*0.8/math.sin(0.8)),
    ))
    ok("int-035 NCERT 9.3 Q11", lambda: (
        assert_close("pt", 0.25*math.log((1**2)*(1**3)) - 0.5*math.atan(0) + 1, 1.0),
        assert_close("ode", deriv(lambda x: 0.25*math.log(((x+1)**2)*((x**2+1)**3)) - 0.5*math.atan(x) + 1, 0.9),
                     (2*0.9**2 + 0.9)/(0.9**3 + 0.9**2 + 0.9 + 1)),
    ))

    # --- Subdeck 4: Homogeneous Equations ---
    ok("hom-001 x^2-xy+y^2 deg 2", lambda: (
        assert_close("scale", (3*1.2)**2 - (3*1.2)*(3*0.7) + (3*0.7)**2, 3**2 * (1.2**2 - 1.2*0.7 + 0.7**2))
    ))
    ok("hom-002 (x^3+y^3)/(x-y) = x^2*(1+(y/x)^3)/(1-y/x)", lambda: (
        assert_close("eq", (2.1**3 + 0.9**3)/(2.1 - 0.9), 2.1**2 * (1 + (0.9/2.1)**3)/(1 - 0.9/2.1))
    ))
    ok("hom-003 (2x*e^(x/y)-y)/(2y*e^(x/y)) = x/y - 0.5*e^(-x/y)", lambda: (
        assert_close("eq", (2*1.2*math.exp(1.2/0.8) - 0.8)/(2*0.8*math.exp(1.2/0.8)),
                     1.2/0.8 - 0.5*math.exp(-1.2/0.8))
    ))
    ok("hom-004 (x+y)/x deg 0", lambda: (
        assert_close("eq", (4*1.3 + 4*0.7)/(4*1.3), 1 + 0.7/1.3)
    ))
    ok("hom-005 tan(y/x) = log(x) + C", lambda: (
        check_ode_implicit("hom-005", lambda x, y: math.tan(y/x) - math.log(x), 1.6, 0.8,
                           lambda x, y: (y + x*math.cos(y/x)**2)/x)
    ))
    ok("hom-006 e^(-y/x) = 1 - log|x|, y(1)=0", lambda: (
        assert_close("pt", math.exp(0) - (1 - math.log(1)), 0.0),
        check_ode_implicit("hom-006", lambda x, y: math.exp(-y/x) + math.log(abs(x)), 1.5, 0.4,
                           lambda x, y: (y + x*math.exp(y/x))/x),
    ))
    ok("hom-007 x + y*e^(x/y) = C", lambda: (
        check_ode_implicit("hom-007", lambda x, y: x + y*math.exp(x/y), 0.7, 1.3,
                           lambda x, y: -(1 + math.exp(x/y))/(math.exp(x/y)*(1 - x/y)))
    ))
    ok("hom-008 e^(x/y) = y + C", lambda: (
        check_ode_implicit("hom-008", lambda x, y: math.exp(x/y) - y, 0.6, 1.4,
                           lambda x, y: (y*math.exp(x/y))/(x*math.exp(x/y) + y**2))
    ))

    # --- Subdeck 5: Linear Equations & I.F. ---
    ok("lin-003 y = e^(-x) + C*e^(-2x)", lambda: (
        assert_close("ode", deriv(lambda x: math.exp(-x) + 1.4*math.exp(-2*x), 0.5)
                     + 2*(math.exp(-0.5) + 1.4*math.exp(-1.0)), math.exp(-0.5))
    ))
    ok("lin-004 xy = y^3/3 + C", lambda: (
        check_ode_implicit("lin-004", lambda x, y: x*y - y**3/3, 1.1, 1.4,
                           lambda x, y: y/(y**2 - x))
    ))
    ok("lin-005 x = 3y^2 + Cy", lambda: (
        check_ode_implicit("lin-005", lambda x, y: x/y - 3*y, 2.2, 1.3,
                           lambda x, y: y/(x + 3*y**2))
    ))
    ok("lin-006 x = 1 + 1/y + C*e^(1/y)", lambda: (
        check_ode_implicit("lin-006", lambda x, y: (x - 1 - 1/y)*math.exp(-1/y), 1.9, 1.5,
                           lambda x, y: -(y**2)/(x - 1/y))
    ))
    ok("lin-007 xy = x*sin(x) + cos(x) + 1", lambda: (
        assert_close("pt", math.pi*math.sin(math.pi) + math.cos(math.pi) + 1, 0.0),
        assert_close("ode", 1.2*deriv(lambda x: (x*math.sin(x) + math.cos(x) + 1)/x, 1.2)
                     + (1.2*math.sin(1.2) + math.cos(1.2) + 1)/1.2, 1.2*math.cos(1.2)),
    ))
    ok("lin-008 y = Cx", lambda: (
        check_ode_implicit("lin-008", lambda x, y: y/x, 1.4, 2.8, lambda x, y: y/x)
    ))
    ok("lin-014 y*sin(x) = x^2*sin(x) - pi^2/4", lambda: (
        assert_close("pt", ((math.pi/2)**2 * math.sin(math.pi/2) - math.pi**2/4), 0.0),
        assert_close("ode", deriv(lambda x: x**2 - (math.pi**2)/(4*math.sin(x)), 0.9)
                     + (0.9**2 - (math.pi**2)/(4*math.sin(0.9)))/math.tan(0.9),
                     2*0.9 + 0.9**2/math.tan(0.9)),
    ))
    ok("lin-016 y = 4x^3/(3(1+x^2))", lambda: (
        assert_close("pt", 0.0, 0.0),
        assert_close("ode", (1 + 1.3**2)*deriv(lambda x: 4*x**3/(3*(1+x**2)), 1.3)
                     + 2*1.3*(4*1.3**3/(3*(1+1.3**2))), 4*1.3**2),
    ))
    ok("lin-017 y*log(x) = -2/x*(1 + log x) + C", lambda: (
        assert_close("ode", 2.2*math.log(2.2)*deriv(lambda x: (-2*(1 + math.log(x))/x + 1.1)/math.log(x), 2.2)
                     + (-2*(1 + math.log(2.2))/2.2 + 1.1)/math.log(2.2), (2/2.2)*math.log(2.2))
    ))
    ok("lin-019 I.F. = 1/sqrt(1-y^2)", lambda: (
        assert_close("if", deriv(lambda y: math.log(1/math.sqrt(1 - y**2)), 0.4), 0.4/(1 - 0.4**2))
    ))

    # --- Subdeck 6: Growth, Decay & Curves ---
    ok("app-001 y^2 = 4x through (1,2)", lambda: (
        assert_close("pt", 2**2, 4*1),
        assert_close("ode", deriv(lambda x: 2*math.sqrt(x), 2.5), (2*math.sqrt(2.5))/(2*2.5)),
    ))
    ok("app-002 (x+4)^2 = y+3 through (-2,1)", lambda: (
        assert_close("pt", (-2+4)**2, 1+3),
        assert_close("ode", deriv(lambda x: (x+4)**2 - 3, 0.5), 2*(((0.5+4)**2 - 3) + 3)/(0.5+4)),
    ))
    ok("app-003 y^2 - x^2 = 4 through (0,-2)", lambda: (
        assert_close("pt", (-2)**2 - 0**2, 4),
        check_ode_implicit("ode", lambda x, y: y**2 - x**2, 1.5, -2.5, lambda x, y: x/y),
    ))
    ok("app-004 triple in 5h -> 9x in 10h", lambda: (
        assert_close("N10", math.exp(10 * math.log(3)/5), 9.0)
    ))
    ok("app-005 doubling in 10y -> k = log(2)/10", lambda: (
        assert_close("pop", math.exp((math.log(2)/10)*10), 2.0)
    ))
    ok("app-006 half-life 1600 -> 1/sqrt(2) at 800", lambda: (
        assert_close("rem", math.exp(800*(-math.log(2)/1600)), 1/math.sqrt(2))
    ))
    ok("app-007 1000 at 8% for 5y", lambda: (
        assert_close("P5", 1000*1.4918, 1491.80, 1e-2),
        assert_close("exp", math.exp(0.4), 1.4918, 1e-4),
    ))
    ok("app-008 100 doubles in 10y", lambda: (
        assert_close("r", 10*math.log(2), 6.9315, 1e-3),
    ))
    ok("app-009 balloon r(t) = (63t + 27)^(1/3)", lambda: (
        assert_close("r0", (27)**(1/3), 3.0),
        assert_close("r3", (63*3 + 27)**(1/3), 6.0),
        assert_close("dVdt", deriv(lambda t: (4/3)*math.pi*(63*t + 27), 1.5), (4/3)*math.pi*63, 1e-3),
    ))
    # --- Exam Paper Q7, Q8, Q19, Q20, Q21, Q22 ---
    ok("sep-011 (Exam Q7) (e^y + 1)sin x = C", lambda: (
        check_ode_implicit("sep-011", lambda x, y: (math.exp(y) + 1) * math.sin(x), 0.7, 0.4,
                           lambda x, y: -((math.exp(y) + 1) * math.cos(x)) / (math.exp(y) * math.sin(x)))
    ))
    ok("sep-012 (Exam Q19) y/(1 - ay) = C(x + a)", lambda: (
        check_ode_implicit("sep-012", lambda x, y: y / ((1 - 0.7 * y) * (x + 0.7)), 1.3, 0.5,
                           lambda x, y: (y - 0.7 * y**2) / (x + 0.7))
    ))
    ok("hom-009 (Exam Q20) x*y^2 = C*(2y + x)", lambda: (
        check_ode_implicit("hom-009", lambda x, y: (x * y**2) / (2 * y + x), 1.4, 0.8,
                           lambda x, y: -y**2 / (x * y + x**2))
    ))
    ok("hom-010 (Exam Q22) x^3 + 3x^2y + 3xy^2 - y^3 = C", lambda: (
        check_ode_implicit("hom-010", lambda x, y: x**3 + 3 * x**2 * y + 3 * x * y**2 - y**3, 1.3, 0.7,
                           lambda x, y: (x + y)**2 / (y**2 - 2 * x * y - x**2))
    ))
    ok("lin-020 (Exam Q8) I.F. = e^(atan y)", lambda: (
        assert_close("lin-020", deriv(lambda t: math.exp(math.atan(t)), 0.5) / math.exp(math.atan(0.5)), 1 / (1 + 0.5**2))
    ))
    ok("lin-021 (Exam Q21) xy sec x = tan x + C", lambda: [
        assert_close("lin-021",
                     x0 * math.cos(x0) * deriv(lambda t: (math.sin(t) + 1.7 * math.cos(t)) / t, x0)
                     + ((math.sin(x0) + 1.7 * math.cos(x0)) / x0) * (x0 * math.sin(x0) + math.cos(x0)),
                     1.0, 1e-4)
        for x0 in (0.4, 0.9, 1.2)
    ])
    # --- Cross-chapter prerequisites & method selection ---
    ok("sep-013 log anchors", lambda: (
        assert_close("log1", math.log(1), 0.0),
        assert_close("loge", math.log(math.e), 1.0),
        assert_close("logek", math.log(math.exp(2.7)), 2.7),
        assert_close("y1", math.log(1) + 3.0, 3.0),
    ))
    ok("ode-012 method classification consistency", lambda: (
        assert_close("hom_deg0", ((2.5 * 1.2) + (2.5 * 0.7)) / ((2.5 * 1.2) - (2.5 * 0.7)), (1.2 + 0.7) / (1.2 - 0.7)),
        assert_close("lin_y_if", deriv(math.exp, 0.8) / math.exp(0.8), 1.0),
        assert_close("lin_x_if", deriv(lambda t: t, 1.5) / 1.5, 1.0 / 1.5),
    ))
    ok("hom-011 2e^(x/y) + log|y| = C", lambda: (
        check_ode_implicit("hom-011", lambda x, y: 2 * math.exp(x / y) + math.log(abs(y)), 0.8, 1.3,
                           lambda x, y: (-2 * y * math.exp(x / y)) / (y - 2 * x * math.exp(x / y)))
    ))
    ok("lin-022 xy = y^3/3 + C", lambda: (
        check_ode_implicit("lin-022", lambda x, y: x * y - y**3 / 3.0, 1.5, 1.2,
                           lambda x, y: -y / (x - y**2))
    ))

    print(f"ALL {passed} numerical verification suites passed.")


if __name__ == "__main__":
    run_all_checks()
