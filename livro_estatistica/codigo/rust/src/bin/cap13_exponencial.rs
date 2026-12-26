use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Exp};

fn main() {
    let mut rng = StdRng::seed_from_u64(25);
    let exp = Exp::new(3.0).unwrap();
    let t: Vec<f64> = (0..50).map(|_| exp.sample(&mut rng)).collect();
    let (n, soma) = (t.len() as f64, t.iter().sum::<f64>());
    // log L(taxa) = n ln(taxa) - taxa * soma; maximizamos por busca da seção áurea
    let log_l = |taxa: f64| n * taxa.ln() - taxa * soma;
    let (mut a, mut b) = (0.01, 20.0);
    let r = (5.0_f64.sqrt() - 1.0) / 2.0;
    while b - a > 1e-8 {
        let (c, d) = (b - r * (b - a), a + r * (b - a));
        if log_l(c) > log_l(d) { b = d } else { a = c }
    }
    println!("EMV numérico:    {:.4}", (a + b) / 2.0);
    println!("fórmula 1/média: {:.4}", n / soma);
}
