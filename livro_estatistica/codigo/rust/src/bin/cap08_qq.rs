use estatistica::{coluna, ler_csv};
use statrs::distribution::{ContinuousCDF, Normal};

fn correlacao(x: &[f64], y: &[f64]) -> f64 {
    let n = x.len() as f64;
    let (mx, my) = (x.iter().sum::<f64>() / n, y.iter().sum::<f64>() / n);
    let sxy: f64 = x.iter().zip(y).map(|(a, b)| (a - mx) * (b - my)).sum();
    let sxx: f64 = x.iter().map(|a| (a - mx).powi(2)).sum();
    let syy: f64 = y.iter().map(|b| (b - my).powi(2)).sum();
    sxy / (sxx * syy).sqrt()
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let z = Normal::new(0.0, 1.0).unwrap();
    for nome in ["bp", "target"] {
        let mut x = coluna(&nomes, &cols, nome).to_vec();
        x.sort_by(|a, b| a.total_cmp(b));
        let n = x.len();
        // quantil teórico da i-ésima menor observação
        let q: Vec<f64> = (1..=n)
            .map(|i| z.inverse_cdf((i as f64 - 0.5) / n as f64)).collect();
        println!("{nome}: correlação do Q-Q = {:.4}", correlacao(&q, &x));
    }
}
