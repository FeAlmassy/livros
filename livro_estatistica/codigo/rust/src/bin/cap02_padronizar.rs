use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let x = coluna(&nomes, &cols, "bmi");
    let n = x.len() as f64;
    let m = x.iter().sum::<f64>() / n;
    let s = (x.iter().map(|v| (v - m).powi(2)).sum::<f64>() / (n - 1.0)).sqrt();
    let z: Vec<f64> = x.iter().map(|v| (v - m) / s).collect();

    let mz = z.iter().sum::<f64>() / n;
    println!("média de z: {:.3}", mz.abs());
    for k in [1.0_f64, 2.0, 3.0] {
        let dentro = z.iter().filter(|v| v.abs() < k).count();
        let lim = 1.0 - 1.0 / (k * k);
        println!("|z| < {k}: {:.3}   Chebyshev: >= {lim:.3}", dentro as f64 / n);
    }
}
