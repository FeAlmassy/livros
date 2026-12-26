use estatistica::{coluna, ler_csv};
use rand::{Rng, SeedableRng, rngs::StdRng};

fn mediana(v: &mut [f64]) -> f64 {
    v.sort_by(|a, b| a.total_cmp(b));
    let n = v.len();
    if n % 2 == 1 { v[n / 2] } else { (v[n / 2 - 1] + v[n / 2]) / 2.0 }
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let y = coluna(&nomes, &cols, "target");
    let mut rng = StdRng::seed_from_u64(27);
    let n = y.len();
    let mut boot: Vec<f64> = (0..10_000)
        .map(|_| {
            let mut r: Vec<f64> = (0..n).map(|_| y[rng.random_range(0..n)]).collect();
            mediana(&mut r)
        })
        .collect();
    let m = boot.iter().sum::<f64>() / boot.len() as f64;
    let ep = (boot.iter().map(|b| (b - m).powi(2)).sum::<f64>() / 9_999.0).sqrt();
    println!("mediana: {:.1}, EP bootstrap {ep:.2}", mediana(&mut y.to_vec()));
    boot.sort_by(|a, b| a.total_cmp(b));
    println!("IC 95% percentil: [{:.1}, {:.1}]", boot[250], boot[9749]);
}
