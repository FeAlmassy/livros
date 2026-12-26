fn main() {
    let (mu, sigma, n) = (2.0_f64, 4.0_f64, 10.0);
    let eqm = |c: f64| ((c - 1.0) * mu).powi(2) + c * c * sigma * sigma / n;
    // busca numa grade de 0 a 1,5, de 0,01 em 0,01
    let (melhor, minimo) = (0..=150)
        .map(|k| k as f64 / 100.0)
        .map(|c| (c, eqm(c)))
        .fold((0.0, f64::INFINITY), |a, b| if b.1 < a.1 { b } else { a });
    println!("c que minimiza o EQM: {melhor:.2}  (fórmula {:.2})",
             mu * mu / (mu * mu + sigma * sigma / n));
    println!("EQM em c = 1: {:.3};  no melhor c: {minimo:.3}", eqm(1.0));
}
