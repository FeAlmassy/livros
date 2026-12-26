use estatistica::{coluna, ler_csv};
use statrs::distribution::{ContinuousCDF, StudentsT};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let bp = coluna(&nomes, &cols, "bp");
    // as mesmas 25 linhas que o pandas sorteou (lidas do arquivo que ele gravou)
    let (_, c) = ler_csv("dados/cap14_amostra.csv");
    let x = &c[0];
    let n = x.len() as f64;
    let m = x.iter().sum::<f64>() / n;
    let s = (x.iter().map(|v| (v - m).powi(2)).sum::<f64>() / (n - 1.0)).sqrt();
    let ep = s / n.sqrt();
    let t = StudentsT::new(0.0, 1.0, n - 1.0).unwrap().inverse_cdf(0.975);
    println!("n = {n}: média {m:.2}, EP {ep:.2}");
    println!("IC 95% (t):  [{:.2}, {:.2}]", m - t * ep, m + t * ep);
    println!("média dos 442: {:.2}", bp.iter().sum::<f64>() / bp.len() as f64);
}
