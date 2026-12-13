# Torricelli borazani (r(x) = 1/x, x >= 1): hacim ve yuzey alani hesabi.
# Symbolics ile turev ve kapali formul dogrulamasi, QuadGK ile sayisal karsilastirma.
# Calistirma: julia --project=. solve.jl

using QuadGK
using Symbolics

# ------------------------------------------------------------ bicimlendirme
function fmt_fixed(x::Real, d::Int)
    v = round(Float64(x); digits=d)
    v == 0 && (v = 0.0)
    s = string(v)
    if occursin('e', s) || occursin('E', s)
        neg = Float64(x) < 0
        n = round(Int128, abs(Float64(x)) * 10.0^d)
        p = Int128(10)^d
        ip, fp = divrem(n, p)
        return (neg ? "-" : "") * string(ip) * "." * lpad(string(fp), d, '0')
    end
    parts = split(s, '.')
    return parts[1] * "." * rpad(parts[2], d, '0')
end

function fmt_sci(x::Real, d::Int=2)
    v = Float64(x)
    if v == 0.0
        return "0." * repeat("0", d) * "e+00"
    end
    e = floor(Int, log10(abs(v)))
    m = v / 10.0^e
    if round(abs(m); digits=d) >= 10.0
        m /= 10.0
        e += 1
    end
    esgn = e >= 0 ? "+" : "-"
    return fmt_fixed(m, d) * "e" * esgn * lpad(string(abs(e)), 2, '0')
end

# ------------------------------------------------------------ model fonksiyonlari
volume(L::Real) = pi * (1.0 - 1.0 / L)

function surface_closed(L::Real)
    Lf = Float64(L)
    return pi * (asinh(Lf^2) - sqrt(Lf^4 + 1.0) / Lf^2 + sqrt(2.0) - asinh(1.0))
end

function surface_quadgk(L::Real)
    # u = ln x donusumu: S(L) = 2 pi * integral_0^(ln L) sqrt(1 + exp(-4u)) du
    val, err = quadgk(u -> sqrt(1.0 + exp(-4.0 * u)), 0.0, log(Float64(L)); rtol=1e-12, atol=1e-14)
    return 2.0 * pi * val, 2.0 * pi * err
end

# ------------------------------------------------------------ a) sembolik turev ve integrand
function section_a()
    println("=== (a) Sembolik turev ve yuzey alani integrandi ===")
    @variables x
    @variables pi_s
    D = Differential(x)

    r_sym = 1 / x
    dr_sym = expand_derivatives(D(r_sym))
    integrand_from_formula = 2 * pi_s * r_sym * sqrt(1 + dr_sym^2)
    integrand_target = 2 * pi_s * (1 / x) * sqrt(1 + x^(-4))
    diff_integrand = simplify(integrand_from_formula - integrand_target)

    println("r(x)                              = ", r_sym)
    println("r'(x) = d/dx (1/x)                = ", dr_sym)
    println("2*pi*r*sqrt(1 + r'^2)             = ", replace(string(integrand_from_formula), "pi_s" => "pi"))
    println("2*pi*(1/x)*sqrt(1 + x^-4)         = ", replace(string(integrand_target), "pi_s" => "pi"))
    println("sadelestirilmis fark              = ", replace(string(diff_integrand), "pi_s" => "pi"))
    println("ozdeslik dogrulandi               = ", isequal(diff_integrand, 0))
    println()
end

# ------------------------------------------------------------ b) ilkel fonksiyon ve kapali formul
function section_b()
    println("=== (b) Ilkel fonksiyon ve kapali formul dogrulamasi ===")
    @variables x
    D = Differential(x)

    F_sym = (1 // 2) * (asinh(x^2) - sqrt(x^4 + 1) / x^2)
    dF_sym = expand_derivatives(D(F_sym))
    dF_simp = simplify(dF_sym)
    integrand_sym = (1 / x) * sqrt(1 + x^(-4))
    diff_sym = simplify(dF_sym - integrand_sym)

    println("F(x)                              = ", F_sym)
    println("dF/dx (ham)                       = ", dF_sym)
    println("dF/dx (sadelestirilmis)           = ", dF_simp)
    println("integrand g(x) = (1/x)sqrt(1+x^-4)= ", integrand_sym)
    println("simplify(dF/dx - g(x))            = ", diff_sym)

    if isequal(diff_sym, 0)
        println("Yontem: sembolik sadelestirme sifira indi.")
    else
        println("Yontem: sembolik sadelestirme sifira inmedi (sqrt icindeki x^4 carpanini x > 0 kosulu olmadan disari cikarmiyor); sayisal kontrol yapiliyor.")
        diff_fn = build_function(diff_sym, x; expression=Val{false})
        pts = [1.0, 1.5, 2.0, 3.0, 10.0, 100.0, 1e3, 1e6]
        println(rpad("x", 12), " | ", lpad("dF/dx - g(x)", 16), " | ", lpad("|fark|", 14))
        println(repeat("-", 48))
        max_err = 0.0
        for xv in pts
            d = Float64(diff_fn(xv))
            ae = abs(d)
            max_err = max(max_err, ae)
            println(rpad(string(xv), 12), " | ", lpad(fmt_sci(d, 4), 16), " | ", lpad(fmt_sci(ae, 4), 14))
        end
        println("Maksimum |fark|                   = ", fmt_sci(max_err, 4))
        @assert max_err < 1e-12 "Sayisal dogrulama basarisiz: max_err = $max_err"
    end

    println("Kapali formul: S(L) = 2*pi*(F(L) - F(1))")
    println("             = pi * (asinh(L^2) - sqrt(L^4 + 1)/L^2 + sqrt(2) - asinh(1))")
    println()
end

# ------------------------------------------------------------ c) tablo ve QuadGK karsilastirmasi
function section_c()
    println("=== (c) Hacim ve yuzey alani tablosu (kapali formul ve QuadGK) ===")
    println("QuadGK degisken donusumu: u = ln x => S(L) = 2*pi * integral_0^(ln L) sqrt(1 + exp(-4u)) du")
    println()
    header = join([
        lpad("L", 9),
        lpad("V(L)", 12),
        lpad("S(L) kapali", 15),
        lpad("S(L) QuadGK", 15),
        lpad("2 pi ln L", 15),
        lpad("S - 2 pi ln L", 15),
    ], " | ")
    println(header)
    println(repeat("-", length(header)))

    max_diff = 0.0
    for L in (10, 1_000, 1_000_000)
        v = volume(L)
        sc = surface_closed(L)
        sq, _ = surface_quadgk(L)
        lb = 2.0 * pi * log(Float64(L))
        delta = sc - lb
        diff_q = abs(sc - sq)
        max_diff = max(max_diff, diff_q)

        row = join([
            lpad(string(L), 9),
            lpad(fmt_fixed(v, 8), 12),
            lpad(fmt_fixed(sc, 10), 15),
            lpad(fmt_fixed(sq, 10), 15),
            lpad(fmt_fixed(lb, 10), 15),
            lpad(fmt_fixed(delta, 10), 15),
        ], " | ")
        println(row)
    end
    println()
    println("Maksimum |S_kapali - S_QuadGK|    = ", fmt_sci(max_diff, 4))
    @assert max_diff < 1e-9 "Kapali formul ile QuadGK farki >= 1e-9: $max_diff"
    println()
end

# ------------------------------------------------------------ d) asimptotik sabit
function section_d()
    println("=== (d) S(L) - 2 pi ln L farkinin L -> inf limiti ===")
    limit_val = pi * (log(2.0) - 1.0 + sqrt(2.0) - asinh(1.0))
    println("lim_{L->inf} (S(L) - 2*pi*ln(L)) = pi * (ln 2 - 1 + sqrt(2) - asinh(1))")
    println("                                 = ", fmt_fixed(limit_val, 12))
    println()
end

# ------------------------------------------------------------ e) her on katin alan katkisi
function section_e()
    println("=== (e) Her on katin alan katkisi ===")
    per_dec = 2.0 * pi * log(10.0)
    println("Delta S (her 10x kat) = 2 * pi * ln 10 = ", fmt_fixed(per_dec, 12))
end

function main()
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
end

main()
