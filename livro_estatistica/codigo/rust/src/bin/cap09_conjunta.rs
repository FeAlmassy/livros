fn main() {
    // c[x][y] = número de pares (d1, d2) com d1 = x e max = y
    let mut c = [[0u32; 7]; 7];
    for d1 in 1..=6 {
        for d2 in 1..=6 {
            c[d1][d1.max(d2)] += 1;
        }
    }
    println!("X\\Y  1  2  3  4  5  6");
    for x in 1..=6 {
        let linha: Vec<String> = (1..=6).map(|y| format!("{:2}", c[x][y])).collect();
        println!("{x}   {}", linha.join(" "));
    }
    let marg_y: Vec<u32> = (1..=6).map(|y| (1..=6).map(|x| c[x][y]).sum()).collect();
    println!("marginal de Y (x 36): {marg_y:?}");
    let px2: u32 = c[2].iter().sum();
    println!("P(Y = 6 | X = 2) = {}/{px2}", c[2][6]);
}
