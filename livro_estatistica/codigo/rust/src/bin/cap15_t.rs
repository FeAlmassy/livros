use estatistica::{coluna, ler_csv};
use statrs::distribution::{ContinuousCDF, StudentsT};

fn media_var(x: &[f64]) -> (f64, f64, f64) {
    let n = x.len() as f64;
    let m = x.iter().sum::<f64>() / n;
    let v = x.iter().map(|a| (a - m).powi(2)).sum::<f64>() / (n - 1.0);
    (m, v, n)
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let (sexo, y) = (coluna(&nomes, &cols, "sex"), coluna(&nomes, &cols, "target"));
    let grupo = |s: f64| -> Vec<f64> {
        y.iter().zip(sexo).filter(|(_, g)| **g == s).map(|(v, _)| *v).collect()
    };
    let (m1, v1, n1) = media_var(&grupo(1.0));
    let (m2, v2, n2) = media_var(&grupo(2.0));
    let (a, b) = (v1 / n1, v2 / n2);
    let t = (m1 - m2) / (a + b).sqrt();
    // graus de liberdade de Welch-Satterthwaite
    let gl = (a + b).powi(2) / (a * a / (n1 - 1.0) + b * b / (n2 - 1.0));
    let dist = StudentsT::new(0.0, 1.0, gl).unwrap();
    println!("Welch: t = {t:.3}, g.l. = {gl:.1}, p = {:.4}", 2.0 * dist.sf(t.abs()));
    let q = dist.inverse_cdf(0.975) * (a + b).sqrt();
    println!("IC 95% da diferença: [{:.2}, {:.2}]", m1 - m2 - q, m1 - m2 + q);
}
