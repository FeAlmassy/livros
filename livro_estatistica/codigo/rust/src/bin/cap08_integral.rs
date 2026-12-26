use std::f64::consts::PI;

/// Integral de f em [a, b] pela regra de Simpson com n (par) subintervalos.
fn simpson(f: impl Fn(f64) -> f64, a: f64, b: f64, n: usize) -> f64 {
    let h = (b - a) / n as f64;
    let mut s = f(a) + f(b);
    for i in 1..n {
        let peso = if i % 2 == 1 { 4.0 } else { 2.0 };
        s += peso * f(a + i as f64 * h);
    }
    s * h / 3.0
}

fn main() {
    let f = |t: f64| 2.0 * (-2.0 * t).exp(); // exponencial, taxa 2
    // [0, 30] basta: depois disso a densidade é menor que e^(-60)
    let area = simpson(f, 0.0, 30.0, 20_000);
    let media = simpson(|t| t * f(t), 0.0, 30.0, 20_000);
    println!("exponencial: área {area:.6}, E[T] {media:.6}");

    let (mu, sigma) = (170.0, 7.0);
    let g = |x: f64| {
        (-(x - mu) * (x - mu) / (2.0 * sigma * sigma)).exp()
            / (sigma * (2.0 * PI).sqrt())
    };
    let area = simpson(g, mu - 12.0 * sigma, mu + 12.0 * sigma, 20_000);
    let p = simpson(g, 160.0, 180.0, 2_000);
    println!("normal: área {area:.6}, P(160 < X < 180) {p:.6}");
}
