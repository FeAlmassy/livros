/// n! / (n-k)!: produto de k fatores, n (n-1) ... (n-k+1)
fn arranjos(n: u64, k: u64) -> u64 {
    (n - k + 1..=n).product()
}

/// C(n, k), multiplicando e dividindo aos poucos para não estourar
fn comb(n: u64, k: u64) -> u64 {
    let k = k.min(n - k);
    (1..=k).fold(1, |c, i| c * (n - k + i) / i)
}

fn main() {
    println!("5! = {}", arranjos(5, 5));
    println!("arranjos de 10 tomados 3 a 3: {}", arranjos(10, 3));
    println!("combinações de 10 tomadas 3 a 3: {}", comb(10, 3));
    let mega = comb(60, 6);
    println!("Mega-Sena: {mega} jogos; P(acertar com um) = {:.2e}",
             1.0 / mega as f64);
}
