use estatistica::{coluna, ler_csv};

fn cov(a: &[f64], b: &[f64]) -> f64 {
    let n = a.len() as f64;
    let (ma, mb) = (a.iter().sum::<f64>() / n, b.iter().sum::<f64>() / n);
    a.iter().zip(b).map(|(u, v)| (u - ma) * (v - mb)).sum::<f64>() / (n - 1.0)
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let x = coluna(&nomes, &cols, "bmi");
    let y = coluna(&nomes, &cols, "bp");
    let s: Vec<f64> = x.iter().zip(y).map(|(a, b)| a + b).collect();
    let (vx, vy, cxy) = (cov(x, x), cov(y, y), cov(x, y));
    println!("Var(X) = {vx:.2}, Var(Y) = {vy:.2}, Cov(X, Y) = {cxy:.2}");
    println!("Var(X + Y) direto:   {:.2}", cov(&s, &s));
    println!("Var + Var + 2 Cov:   {:.2}", vx + vy + 2.0 * cxy);
}
