use estatistica::{coluna, ler_csv};

fn media(v: &[f64]) -> f64 {
    v.iter().sum::<f64>() / v.len() as f64
}

/// Covariância amostral: soma dos produtos dos desvios, sobre n - 1.
fn cov(x: &[f64], y: &[f64]) -> f64 {
    let (mx, my) = (media(x), media(y));
    let s: f64 = x.iter().zip(y).map(|(a, b)| (a - mx) * (b - my)).sum();
    s / (x.len() as f64 - 1.0)
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let x = coluna(&nomes, &cols, "bmi");
    let y = coluna(&nomes, &cols, "target");

    let c = cov(x, y);
    // cov(x, x) é a variância de x
    let r = c / (cov(x, x).sqrt() * cov(y, y).sqrt());
    println!("covariância: {c:.2}");
    println!("correlação:  {r:.4}");
}
