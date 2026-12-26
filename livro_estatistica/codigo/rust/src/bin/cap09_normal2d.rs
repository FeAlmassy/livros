use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, StandardNormal};

fn main() {
    // X = 10 + 2 Z1;  Y = 20 + 3 (rho Z1 + sqrt(1 - rho^2) Z2), rho = 0,5
    let (s1, s2, rho) = (2.0, 3.0, 0.5_f64);
    let mut rng = StdRng::seed_from_u64(14);
    let n = 100_000;
    let mut pares = Vec::with_capacity(n);
    for _ in 0..n {
        let z1: f64 = StandardNormal.sample(&mut rng);
        let z2: f64 = StandardNormal.sample(&mut rng);
        let x = 10.0 + s1 * z1;
        let y = 20.0 + s2 * (rho * z1 + (1.0 - rho * rho).sqrt() * z2);
        pares.push((x, y));
    }
    let nf = n as f64;
    let mx = pares.iter().map(|p| p.0).sum::<f64>() / nf;
    let my = pares.iter().map(|p| p.1).sum::<f64>() / nf;
    // média de f(par) sobre os pares, com divisor n - 1
    let c = |f: &dyn Fn(&(f64, f64)) -> f64| {
        pares.iter().map(f).sum::<f64>() / (nf - 1.0)
    };
    let vx = c(&|p| (p.0 - mx).powi(2));
    let vy = c(&|p| (p.1 - my).powi(2));
    let cxy = c(&|p| (p.0 - mx) * (p.1 - my));
    println!("covariância amostral: [[{vx:.2}, {cxy:.2}], [{cxy:.2}, {vy:.2}]]");
    println!("correlação: {:.3}  (teórica 0.500)", cxy / (vx * vy).sqrt());
}
