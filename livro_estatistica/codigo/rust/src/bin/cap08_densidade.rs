use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Distribution, Normal};

fn main() {
    let mut rng = StdRng::seed_from_u64(12);
    let normal = Normal::new(170.0, 7.0).unwrap();
    let n = 100_000;
    let (a, b, k) = (140.0, 200.0, 30);
    let largura = (b - a) / k as f64;
    let mut cont = vec![0u32; k];
    for _ in 0..n {
        let v: f64 = normal.sample(&mut rng);
        if v >= a && v < b {
            cont[((v - a) / largura) as usize] += 1;
        }
    }
    // altura de densidade = fração / largura; área = altura * largura
    let area: f64 = cont.iter()
        .map(|&c| c as f64 / n as f64 / largura * largura).sum();
    println!("soma das áreas: {area:.4}");
}
