use std::{collections::HashSet, env, error::Error, fs, str::FromStr};

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Button {
    Append(u64),
    Mul(u64),
    Div(u64),
    Replace { from: u64, to: u64 },
    Oct,
    Bksp,
}

impl Button {
    pub fn apply(self, value: u64) -> u64 {
        match self {
            Button::Append(a) => {
                let digits = if a == 0 { 1 } else { a.ilog10() + 1 };
                value * 10_u64.pow(digits) + a
            }
            Button::Mul(a) => value * a,
            Button::Div(a) => value / a,
            Button::Replace { from, to } => value
                .to_string()
                .replace(&from.to_string(), &to.to_string())
                .parse()
                .unwrap_or(0),
            Button::Oct => format!("{:o}", value).parse().unwrap_or(0),
            Button::Bksp => value / 10,
        }
    }
}

impl FromStr for Button {
    type Err = String;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        match s {
            "oct" => Ok(Button::Oct),
            "bksp" => Ok(Button::Bksp),
            _ if let Some(rest) = s.strip_prefix('*') => rest
                .parse::<u64>()
                .map(Button::Mul)
                .map_err(|_| format!("Invalid multiplier: {s}")),
            _ if let Some(rest) = s.strip_prefix('/') => rest
                .parse::<u64>()
                .map(Button::Div)
                .map_err(|_| format!("Invalid divisor: {s}")),
            _ if let Some((from_str, to_str)) = s.split_once("->") => {
                let from = from_str
                    .parse::<u64>()
                    .map_err(|_| format!("Invalid 'from' in {s}"))?;
                let to = to_str
                    .parse::<u64>()
                    .map_err(|_| format!("Invalid 'to' in {s}"))?;
                Ok(Button::Replace { from, to })
            }
            _ => s
                .parse::<u64>()
                .map(Button::Append)
                .map_err(|_| format!("Unknown button: {s}")),
        }
    }
}

fn reachable(btns: &[Button], presses: usize) -> HashSet<u64> {
    let mut seen = HashSet::from([0]);
    let mut frontier = HashSet::from([0]);

    for _ in 0..presses {
        frontier = frontier
            .iter()
            .flat_map(|&v| btns.iter().map(move |&btn| btn.apply(v)))
            .collect();
        seen.extend(&frontier);
    }
    seen
}

pub fn reachable_all(buttons: &[Button], limit: u64) -> HashSet<u64> {
    let mut seen = HashSet::from([0]);
    let mut frontier = HashSet::from([0]);

    while !frontier.is_empty() {
        frontier = frontier
            .iter()
            .flat_map(|&v| buttons.iter().map(move |&btn| btn.apply(v)))
            .filter(|&r| r <= limit && seen.insert(r))
            .collect();
    }

    seen
}

fn main() -> Result<(), Box<dyn Error>> {
    let bts: Vec<Button> = fs::read_to_string(
        env::args()
            .nth(1)
            .unwrap_or_else(|| "../input.txt".to_string()),
    )?
    .split_whitespace()
    .map(|s| s.trim_matches(['[', ']']).parse())
    .collect::<Result<_, _>>()?;

    println!("task1: {}", (reachable(&bts, 3).iter().sum::<u64>()));
    println!("task2: {}", (reachable_all(&bts, 9999).iter().sum::<u64>()));
    Ok(())
}
