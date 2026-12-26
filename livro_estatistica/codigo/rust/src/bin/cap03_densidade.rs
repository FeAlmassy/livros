use estatistica::{coluna, ler_csv};
use std::f64::consts::PI;

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let y = coluna(&nomes, &cols, "target");
    let n = y.len() as f64;
    let m = y.iter().sum::<f64>() / n;
    let s = (y.iter().map(|v| (v - m).powi(2)).sum::<f64>() / (n - 1.0)).sqrt();

    // regra de Scott: h = s * n^(-1/5)
    let h = s * n.powf(-0.2);
    println!("janela h = {h:.2}");

    // densidade = média de "morrinhos" normais de largura h
    let morro = |u: f64| (-0.5 * u * u).exp() / (2.0 * PI).sqrt();
    for t in [50.0, 100.0, 150.0, 200.0, 300.0] {
        let d: f64 = y.iter().map(|&v| morro((t - v) / h)).sum::<f64>() / (n * h);
        println!("densidade em {t}: {d:.6}");
    }
}
