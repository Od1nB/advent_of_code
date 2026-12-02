use std::{env, error::Error, fs};

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Color {
    R,
    O,
    Y,
    G,
    B,
    V,
}

impl TryFrom<char> for Color {
    type Error = String;

    fn try_from(c: char) -> Result<Self, Self::Error> {
        match c {
            'r' => Ok(Color::R),
            'o' => Ok(Color::O),
            'y' => Ok(Color::Y),
            'g' => Ok(Color::G),
            'b' => Ok(Color::B),
            'v' => Ok(Color::V),
            _ => Err(format!("invalid color: {c:?}")),
        }
    }
}

fn steps_to(curr: Color, target: Color) -> usize {
    const N: usize = 6;
    let steps = (target as usize + N - curr as usize) % N;
    if steps == 0 { N } else { steps }
}

fn route_rank(c: Color) -> u8 {
    match c {
        Color::R => 0,
        Color::V => 1,
        Color::B => 2,
        Color::G => 3,
        Color::Y => 4,
        Color::O => 5,
    }
}

fn rearrange(prog: &[Color]) -> Vec<Color> {
    let mut out = prog.to_vec();
    out.sort_by_key(|&c| route_rank(c));
    out
}

fn calc_dist(prog: &Vec<Color>) -> usize {
    let mut total = 0;
    let mut curr = Color::R;
    for &c in prog {
        total += steps_to(curr, c);
        curr = c;
    }
    return total;
}

fn main() -> Result<(), Box<dyn Error>> {
    let fname = env::args()
        .nth(1)
        .unwrap_or_else(|| "../input.txt".to_string());
    let program = fs::read_to_string(&fname)?
        .trim()
        .chars()
        .map(Color::try_from)
        .collect::<Result<Vec<_>, _>>()?;

    println!("task1: {}", calc_dist(&program));
    println!("task2: {}", calc_dist(&rearrange(&program)));
    Ok(())
}
