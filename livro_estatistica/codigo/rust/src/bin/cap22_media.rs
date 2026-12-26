use rand::SeedableRng;
use rand::rngs::StdRng;
use rand_distr::{Distribution, StandardNormal};

fn main() {
    let mut rng = StdRng::seed_from_u64(39);
    let n = 10_000;
    let mut z = || -> f64 { StandardNormal.sample(&mut rng) };
    let dados: Vec<(f64, f64)> = (0..n)
        .map(|_| {
            let h = z();
            (h + z(), h + z())
        })
        .collect();
    let mut p1: Vec<f64> = dados.iter().map(|d| d.0).collect();
    p1.sort_by(|a, b| a.total_cmp(b));
    let (q10, q90) = (p1[n / 10], p1[9 * n / 10]);
    for (nome, topo) in [("10% melhores", true), ("10% piores", false)] {
        let dentro = |x: f64| if topo { x >= q90 } else { x <= q10 };
        let g: Vec<_> = dados.iter().filter(|d| dentro(d.0)).collect();
        let k = g.len() as f64;
        let m1 = g.iter().map(|d| d.0).sum::<f64>() / k;
        let m2 = g.iter().map(|d| d.1).sum::<f64>() / k;
        println!("{nome}: prova 1 {m1:+.2}, prova 2 {m2:+.2}");
    }
    let k = n as f64;
    let m1 = p1.iter().sum::<f64>() / k;
    let m2 = dados.iter().map(|d| d.1).sum::<f64>() / k;
    let (mut sxy, mut sxx, mut syy) = (0.0, 0.0, 0.0);
    for (x, y) in &dados {
        sxy += (x - m1) * (y - m2);
        sxx += (x - m1).powi(2);
        syy += (y - m2).powi(2);
    }
    println!("correlação entre as provas: {:.2}", sxy / (sxx * syy).sqrt());
}
