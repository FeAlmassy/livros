use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let n = cols[0].len();
    println!("({n}, {})", nomes.len());

    // contagem de cada código de sexo
    let sexo = coluna(&nomes, &cols, "sex");
    let um = sexo.iter().filter(|&&s| s == 1.0).count();
    println!("sexo 1: {um}");
    println!("sexo 2: {}", n - um);
}
