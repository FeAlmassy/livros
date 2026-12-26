use estatistica::{coluna, ler_csv};

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let idade = coluna(&nomes, &cols, "age");
    let n = idade.len();

    // freq[k] conta as idades em [10k+10, 10k+20)
    let mut freq = [0usize; 7];
    for &x in idade {
        freq[((x - 10.0) / 10.0) as usize] += 1;
    }
    println!("classe     freq    rel  acum");
    let mut acum = 0;
    for (k, &f) in freq.iter().enumerate() {
        acum += f;
        let ini = 10 + 10 * k;
        let rel = f as f64 / n as f64;
        println!("[{ini}, {})  {f:4}  {rel:.3}  {acum:4}", ini + 10);
    }
}
