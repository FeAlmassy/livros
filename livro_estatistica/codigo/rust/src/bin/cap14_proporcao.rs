/// Intervalo de Wald (normal): p ± z raiz(p(1 - p)/n).
fn wald(k: f64, n: f64, z: f64) -> (f64, f64) {
    let p = k / n;
    let m = z * (p * (1.0 - p) / n).sqrt();
    (p - m, p + m)
}

/// Intervalo de Wilson: os p para os quais |p̂ - p| <= z raiz(p(1 - p)/n).
fn wilson(k: f64, n: f64, z: f64) -> (f64, f64) {
    let p = k / n;
    let centro = (p + z * z / (2.0 * n)) / (1.0 + z * z / n);
    let raiz = (p * (1.0 - p) / n + z * z / (4.0 * n * n)).sqrt();
    let meia = z / (1.0 + z * z / n) * raiz;
    (centro - meia, centro + meia)
}

fn main() {
    let z = 1.959964;
    for (k, n) in [(520.0, 1000.0), (2.0, 20.0)] {
        let (a, b) = wald(k, n, z);
        println!("{k:>3}/{n:<4} normal: [{a:.4}, {b:.4}]");
        let (a, b) = wilson(k, n, z);
        println!("{k:>3}/{n:<4} wilson: [{a:.4}, {b:.4}]");
    }
}
