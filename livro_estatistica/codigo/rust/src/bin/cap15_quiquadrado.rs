use statrs::distribution::{ChiSquared, ContinuousCDF};

fn main() {
    let t = [[142.0, 201.0], [79.0, 20.0]];
    let linhas: Vec<f64> = t.iter().map(|l| l.iter().sum()).collect();
    let colunas: Vec<f64> = (0..2).map(|j| t[0][j] + t[1][j]).collect();
    let total: f64 = linhas.iter().sum();
    let mut qui2 = 0.0;
    for i in 0..2 {
        for j in 0..2 {
            let e = linhas[i] * colunas[j] / total; // esperado sob independência
            qui2 += (t[i][j] - e).powi(2) / e;
            print!("{e:7.1}");
        }
        println!();
    }
    let p = ChiSquared::new(1.0).unwrap().sf(qui2);
    println!("qui² = {qui2:.2}, g.l. = 1, p = {p:.1e}");
}
