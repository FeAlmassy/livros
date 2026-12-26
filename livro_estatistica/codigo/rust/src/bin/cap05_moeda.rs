use rand::{Rng, SeedableRng, rngs::StdRng};

fn main() {
    let mut rng = StdRng::seed_from_u64(5);
    let mut caras = 0u32;
    for n in 1..=10_000u32 {
        if rng.random_bool(0.5) {
            caras += 1;
        }
        if [10, 100, 1000, 10_000].contains(&n) {
            let p = caras as f64 / n as f64;
            println!("n = {n:>6}: fração de caras {p:.4}");
        }
    }
}
