use rand::{Rng, SeedableRng, rngs::StdRng};
use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let mut rng = StdRng::seed_from_u64(32);
    let normal = Normal::new(0.0, 1.0).unwrap();
    let (n_max, passo, reps, p0) = (20_000, 500, 2000, 0.10);
    let (mut espiando, mut no_fim) = (0, 0);
    for _ in 0..reps {
        let (mut ca, mut cb, mut achou) = (0.0, 0.0, false);
        for i in 1..=n_max {
            ca += rng.random_bool(p0) as u32 as f64;
            cb += rng.random_bool(p0) as u32 as f64;
            if i % passo == 0 {
                let m = i as f64;
                let pc = (ca + cb) / (2.0 * m);
                let z = (cb - ca) / m / (pc * (1.0 - pc) * 2.0 / m).sqrt();
                let p = 2.0 * normal.sf(z.abs());
                achou |= p < 0.05;
                if i == n_max && p < 0.05 { no_fim += 1 }
            }
        }
        espiando += achou as u32;
    }
    let r = reps as f64;
    println!("falsos positivos olhando só no fim: {:.3}", no_fim as f64 / r);
    println!("falsos positivos espiando 40 vezes: {:.3}", espiando as f64 / r);
}
