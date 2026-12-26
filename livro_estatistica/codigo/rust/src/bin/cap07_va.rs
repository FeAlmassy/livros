fn main() {
    // X = soma de dois dados; p[x] = número de pares com soma x, sobre 36
    let mut cont = [0u32; 13];
    for d1 in 1..=6 {
        for d2 in 1..=6 {
            cont[d1 + d2] += 1;
        }
    }
    let p = |x: usize| cont[x] as f64 / 36.0;
    let ex: f64 = (2..=12).map(|x| x as f64 * p(x)).sum();
    let vx: f64 = (2..=12).map(|x| (x as f64 - ex).powi(2) * p(x)).sum();
    println!("contagens: {:?}", &cont[2..]);
    println!("E[X] = {ex:.4}, Var(X) = {vx:.4}");
}
