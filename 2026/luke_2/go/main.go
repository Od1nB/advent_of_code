package main

import (
	"cmp"
	"fmt"
	"io"
	"os"
	"path"
	"slices"
	"strings"
)

var (
	task1   int
	task2   int
	pattern = "roygbv"
)

const size = 100

func main() {
	filename := "input.txt"
	if len(os.Args) > 1 {
		filename = os.Args[1]
	}

	f, err := os.Open(path.Join("..", filename))
	if err != nil {
		panic(err)
	}
	defer f.Close()
	bs, err := io.ReadAll(f)
	must(err)
	program := strings.TrimSpace(string(bs))

	task1 = calcDist(program)
	task2 = calcDist(rearrange(program))

	fmt.Println("task1: ", task1)
	fmt.Println("task2: ", task2)

}

func rearrange(prog string) string {
	order := "rvbgyo"
	rs := []rune(prog)
	slices.SortFunc(rs, func(a, b rune) int {
		return cmp.Compare(strings.IndexRune(order, a), strings.IndexRune(order, b))
	})
	return string(rs)
}

func stepsTo(curr, target rune) int {
	steps := ((strings.IndexRune(pattern, target)-strings.IndexRune(pattern, curr))%len(pattern) + len(pattern)) % len(pattern)
	if steps == 0 {
		return len(pattern)
	}
	return steps
}

func calcDist(program string) int {
	total, curr := 0, 'r'
	for _, c := range program {
		total += stepsTo(curr, c)
		curr = c
	}
	return total

}

func must(e error) {
	if e != nil {
		panic(e)
	}
}
