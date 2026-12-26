use estatistica::{coluna, ler_csv};
use rand::{SeedableRng, rngs::StdRng};
use rand_distr::{Beta, Distribution};

fn main() {
    let (nomes, cols) = ler_csv("dados/ab.csv");
    let (g, c) = (coluna(&nomes, &cols, "grupo"), coluna(&nomes, &cols, "converteu"));
    let (mut n, mut k) = ([0.0; 2], [0.0; 2]);
    for (gi, ci) in g.iter().zip(c) {
        n[*gi as usize] += 1.0;
        k[*gi as usize] += ci;
    }
    let post_a = Beta::new(1.0 + k[0], 1.0 + n[0] - k[0]).unwrap();
    let post_b = Beta::new(1.0 + k[1], 1.0 + n[1] - k[1]).unwrap();
    let mut rng = StdRng::seed_from_u64(33);
    let s = 200_000;
    let (mut b_vence, mut perda) = (0, 0.0);
    let mut lift = Vec::with_capacity(s);
    for _ in 0..s {
        let (pa, pb): (f64, f64) = (post_a.sample(&mut rng), post_b.sample(&mut rng));
        b_vence += (pb > pa) as u32;
        perda += (pa - pb).max(0.0);
        lift.push(pb / pa - 1.0);
    }
    lift.sort_by(|x, y| x.total_cmp(y));
    println!("P(B > A) = {:.4}", b_vence as f64 / s as f64);
    println!("lift: mediana {:.1}%, IC 95% [{:.1}%, {:.1}%]",
             100.0 * lift[s / 2], 100.0 * lift[s / 40], 100.0 * lift[s - s / 40]);
    println!("perda esperada se escolher B: {:.1e}", perda / s as f64);
}
