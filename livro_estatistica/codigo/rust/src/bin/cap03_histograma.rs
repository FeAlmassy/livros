use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let x = coluna(&nomes, &cols, "bmi");
    let min = x.iter().cloned().fold(f64::MAX, f64::min);
    let max = x.iter().cloned().fold(f64::MIN, f64::max);

    let k = 12; // número de classes
    let largura = (max - min) / k as f64;
    let mut freq = vec![0usize; k];
    for &v in x {
        // o máximo cairia na classe k; ele fica na última
        let j = (((v - min) / largura) as usize).min(k - 1);
        freq[j] += 1;
    }
    for (j, &f) in freq.iter().enumerate() {
        let ini = min + j as f64 * largura;
        // uma marca para cada 3 pacientes
        println!("{ini:5.1} | {:<30} {f}", "#".repeat(f / 3));
    }
}
