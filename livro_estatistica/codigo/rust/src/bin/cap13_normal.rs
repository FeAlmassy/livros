use estatistica::{coluna, ler_csv};
use statrs::distribution::{Continuous, Normal};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let bp = coluna(&nomes, &cols, "bp");
    let n = bp.len() as f64;
    let mu = bp.iter().sum::<f64>() / n;
    let sigma = (bp.iter().map(|x| (x - mu).powi(2)).sum::<f64>() / n).sqrt();
    println!("EMV: mu = {mu:.3}, sigma = {sigma:.3}");
    let normal = Normal::new(mu, sigma).unwrap();
    let log_l: f64 = bp.iter().map(|&x| normal.ln_pdf(x)).sum();
    println!("log-verossimilhança máxima: {log_l:.2}");
}
