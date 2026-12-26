use estatistica::{coluna, ler_csv, minimos_quadrados};
use statrs::distribution::{ContinuousCDF, StudentsT};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let (x, y) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "target"));
    let linhas: Vec<Vec<f64>> = x.iter().map(|&v| vec![1.0, v]).collect();
    let (beta, inv) = minimos_quadrados(&linhas, y);
    let (n, p) = (y.len() as f64, 2.0);
    let sqr: f64 = linhas.iter().zip(y)
        .map(|(l, yi)| (yi - beta[0] * l[0] - beta[1] * l[1]).powi(2))
        .sum();
    let s2 = sqr / (n - p); // variância dos erros, com n - p graus de liberdade
    let t = StudentsT::new(0.0, 1.0, n - p).unwrap();
    for (j, nome) in ["Intercept", "bmi"].iter().enumerate() {
        let ep = (s2 * inv[j][j]).sqrt();
        let pv = 2.0 * t.sf((beta[j] / ep).abs());
        println!("{nome:>9}: {:9.4} (ep {ep:.4}), p {pv:.1e}", beta[j]);
    }
    println!("sigma estimado: {:.2}", s2.sqrt());
}
