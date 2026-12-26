use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Exp};

fn main() {
    let mut rng = StdRng::seed_from_u64(25);
    let exp = Exp::new(3.0).unwrap();
    let t: Vec<f64> = (0..50).map(|_| exp.sample(&mut rng)).collect();
    let (n, soma) = (t.len() as f64, t.iter().sum::<f64>());
    let log_l = |taxa: f64| n * taxa.ln() - taxa * soma;

    let (emv, h) = (n / soma, 1e-4);
    let curv = -(log_l(emv + h) - 2.0 * log_l(emv) + log_l(emv - h)) / (h * h);
    let formula = n / (emv * emv);
    println!("curvatura -l''(EMV) = {curv:.3}  (fórmula n/taxa² = {formula:.3})");
    let ep = 1.0 / curv.sqrt();
    println!("erro padrão = 1/raiz(curvatura) = {ep:.4}");
    let (a, b) = (emv - 1.96 * ep, emv + 1.96 * ep);
    println!("intervalo aproximado de 95%: [{a:.2}, {b:.2}]");
}
