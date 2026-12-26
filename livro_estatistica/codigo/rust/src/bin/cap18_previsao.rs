use estatistica::{coluna, ler_csv, minimos_quadrados};
use statrs::distribution::{ContinuousCDF, StudentsT};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let (x, y) = (coluna(&nomes, &cols, "bmi"), coluna(&nomes, &cols, "target"));
    let linhas: Vec<Vec<f64>> = x.iter().map(|&v| vec![1.0, v]).collect();
    let (b, inv) = minimos_quadrados(&linhas, y);
    let n = y.len() as f64;
    let res = x.iter().zip(y).map(|(xi, yi)| yi - b[0] - b[1] * xi);
    let sqr: f64 = res.map(|r| r * r).sum();
    let s2 = sqr / (n - 2.0);
    let x0 = [1.0, 30.0];
    // variância da reta em x0: x0ᵀ (XᵀX)⁻¹ x0 vezes s²
    let mut h = 0.0;
    for i in 0..2 {
        for j in 0..2 {
            h += x0[i] * inv[i][j] * x0[j];
        }
    }
    let prev = b[0] + b[1] * 30.0;
    let t = StudentsT::new(0.0, 1.0, n - 2.0).unwrap().inverse_cdf(0.975);
    let (m_ic, m_ip) = (t * (s2 * h).sqrt(), t * (s2 * (1.0 + h)).sqrt());
    println!("previsão para IMC 30: {prev:.1}");
    println!("IC da média:      [{:.1}, {:.1}]", prev - m_ic, prev + m_ic);
    println!("int. de previsão: [{:.1}, {:.1}]", prev - m_ip, prev + m_ip);
}
