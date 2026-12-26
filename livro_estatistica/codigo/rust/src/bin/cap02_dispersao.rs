use estatistica::{coluna, ler_csv};

/// Quantil com interpolação linear (o padrão do numpy).
fn quantil(ord: &[f64], p: f64) -> f64 {
    let h = (ord.len() - 1) as f64 * p;
    let i = h.floor() as usize;
    if i + 1 == ord.len() {
        return ord[i];
    }
    ord[i] + (h - i as f64) * (ord[i + 1] - ord[i])
}

fn main() {
    let (nomes, cols) = ler_csv("dados/diabetes.csv");
    let mut x = coluna(&nomes, &cols, "bmi").to_vec();
    x.sort_by(|a, b| a.total_cmp(b));
    let n = x.len() as f64;

    let media = x.iter().sum::<f64>() / n;
    let sq: f64 = x.iter().map(|v| (v - media).powi(2)).sum();
    let var = sq / (n - 1.0);
    println!("amplitude:  {:.2}", x[x.len() - 1] - x[0]);
    println!("variância:  {var:.3}");
    println!("desvio:     {:.3}", var.sqrt());
    println!("coef. var.: {:.3}", var.sqrt() / media);
    let q: Vec<f64> = [0.25, 0.5, 0.75].iter().map(|&p| quantil(&x, p)).collect();
    println!("quartis:    {:.2} {:.2} {:.2}", q[0], q[1], q[2]);
    println!("IQR:        {:.2}", q[2] - q[0]);
}
