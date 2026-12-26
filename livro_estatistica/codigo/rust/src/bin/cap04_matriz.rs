use estatistica::ler_csv;

fn corr(x: &[f64], y: &[f64]) -> f64 {
    let n = x.len() as f64;
    let (mx, my) = (x.iter().sum::<f64>() / n, y.iter().sum::<f64>() / n);
    let (mut sxy, mut sxx, mut syy) = (0.0, 0.0, 0.0);
    for (a, b) in x.iter().zip(y) {
        sxy += (a - mx) * (b - my);
        sxx += (a - mx).powi(2);
        syy += (b - my).powi(2);
    }
    sxy / (sxx * syy).sqrt() // os n - 1 se cancelam
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    // todas as colunas menos "sex"
    let usar: Vec<usize> = (0..nomes.len()).filter(|&j| nomes[j] != "sex").collect();
    print!("{:>7}", "");
    for &j in &usar {
        print!("{:>7}", nomes[j]);
    }
    println!();
    for &i in &usar {
        print!("{:>7}", nomes[i]);
        for &j in &usar {
            print!("{:>7.2}", corr(&cols[i], &cols[j]));
        }
        println!();
    }
}
