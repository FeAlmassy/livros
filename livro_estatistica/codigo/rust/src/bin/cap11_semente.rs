use rand::{Rng, SeedableRng, rngs::StdRng};

fn lances(semente: u64) -> Vec<u32> {
    let mut rng = StdRng::seed_from_u64(semente);
    (0..8).map(|_| rng.random_range(1..=6)).collect()
}

fn main() {
    println!("semente 42: {:?}", lances(42));
    println!("semente 42: {:?}", lances(42));
    println!("semente 43: {:?}", lances(43));
}
