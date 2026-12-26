use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Cauchy, Distribution, StandardNormal};

fn main() {
    let mut rng = StdRng::seed_from_u64(17);
    let cauchy = Cauchy::new(0.0, 1.0).unwrap();
    let (mut sn, mut sc, mut maior) = (0.0, 0.0, 0.0_f64);
    for k in 1..=1_000_000u32 {
        let z: f64 = StandardNormal.sample(&mut rng);
        let c: f64 = cauchy.sample(&mut rng);
        sn += z;
        sc += c;
        maior = maior.max(c.abs());
        if [100, 10_000, 1_000_000].contains(&k) {
            let kf = k as f64;
            println!("n = {k:>9}: média normal {:8.4}   média Cauchy {:8.4}",
                     sn / kf, sc / kf);
        }
    }
    println!("maior |valor| Cauchy: {maior:.0}");
}
