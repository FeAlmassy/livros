use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Normal};
use statrs::distribution::{ContinuousCDF, StudentsT};

fn main() {
    let mut rng = StdRng::seed_from_u64(30);
    let d = 0.3;
    let (z0, z1) = (Normal::new(0.0, 1.0).unwrap(), Normal::new(d, 1.0).unwrap());
    for n in [20usize, 50, 100, 175, 300] {
        let nf = n as f64;
        let t_dist = StudentsT::new(0.0, 1.0, 2.0 * nf - 2.0).unwrap();
        let crit = t_dist.inverse_cdf(0.975);
        let mut rejeita = 0;
        for _ in 0..4000 {
            let a: Vec<f64> = (0..n).map(|_| z0.sample(&mut rng)).collect();
            let b: Vec<f64> = (0..n).map(|_| z1.sample(&mut rng)).collect();
            let (ma, mb) = (a.iter().sum::<f64>() / nf, b.iter().sum::<f64>() / nf);
            let ss: f64 = a.iter().map(|v| (v - ma).powi(2)).sum::<f64>()
                + b.iter().map(|v| (v - mb).powi(2)).sum::<f64>();
            let sp2 = ss / (2.0 * nf - 2.0); // variância combinada
            let t = (mb - ma) / (sp2 * 2.0 / nf).sqrt();
            rejeita += (t.abs() > crit) as u32;
        }
        let poder = rejeita as f64 / 4000.0;
        println!("n = {n:3}: simulado {poder:.3}");
    }
}
