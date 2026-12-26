use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, StandardNormal, StudentT};

fn mediana(v: &mut [f64]) -> f64 {
    v.sort_by(|a, b| a.total_cmp(b));
    v[v.len() / 2] // n ímpar: o valor do meio
}

fn main() {
    let mut rng = StdRng::seed_from_u64(24);
    let (n, reps) = (25, 100_000);
    let t3 = StudentT::new(3.0).unwrap();
    for nome in ["normal", "t com 3 g.l."] {
        let (mut eqm_media, mut eqm_mediana) = (0.0, 0.0);
        for _ in 0..reps {
            let mut x: Vec<f64> = (0..n)
                .map(|_| if nome == "normal" { StandardNormal.sample(&mut rng) }
                         else { t3.sample(&mut rng) })
                .collect();
            let m = x.iter().sum::<f64>() / n as f64;
            eqm_media += m * m;
            eqm_mediana += mediana(&mut x).powi(2);
        }
        let r = reps as f64;
        println!("{nome:>13}: EQM da média {:.4}, da mediana {:.4}",
                 eqm_media / r, eqm_mediana / r);
    }
}
