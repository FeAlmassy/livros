use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let (x, y) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "target"));
    let n = x.len() as f64;
    let (mx, my) = (x.iter().sum::<f64>() / n, y.iter().sum::<f64>() / n);
    let sxy: f64 = x.iter().zip(y).map(|(a, b)| (a - mx) * (b - my)).sum();
    let sxx: f64 = x.iter().map(|a| (a - mx).powi(2)).sum();
    let b = sxy / sxx;
    let a = my - b * mx;
    println!("fórmulas:   a = {a:.3}, b = {b:.3}");
    let sqr: f64 = x.iter().zip(y).map(|(xi, yi)| (yi - a - b * xi).powi(2)).sum();
    let sqt: f64 = y.iter().map(|yi| (yi - my).powi(2)).sum();
    println!("R² = {:.4}", 1.0 - sqr / sqt);
}
