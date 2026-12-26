use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let x = coluna(&nomes, &cols, "bmi");
    let n = x.len() as f64;
    for c in [25.0, 30.0, 35.0] {
        let abaixo = x.iter().filter(|&&v| v <= c).count();
        println!("F({c}) = {:.3}", abaixo as f64 / n);
    }
}
