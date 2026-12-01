package main

import (
	"bufio"
	"cmp"
	"fmt"
	"maps"
	"os"
	"path"
	"slices"
	"strconv"
)

var (
	task1 int
	task2 int
)

func main() {
	filename := "test.txt"
	if len(os.Args) > 1 {
		filename = os.Args[1]
	}

	f, err := os.Open(path.Join("..", filename))
	if err != nil {
		panic(err)
	}
	defer f.Close()
	scnr := bufio.NewScanner(f)
	defer func() {
		if e := scnr.Err(); e != nil {
			panic(e)
		}
	}()

	nums := make(map[int]int, 0)
	for scnr.Scan() {
		n := mustInt(scnr.Text())
		nums[n] += 1
	}

	sorted := slices.SortedFunc(maps.Keys(nums), func(a, b int) int {
		return cmp.Or(
			cmp.Compare(nums[b], nums[a]),
			cmp.Compare(a, b),
		)
	})

	big3, small3 := sorted[:3], sorted[len(sorted)-3:]
	task1 = big3[0] * big3[1] * big3[2]
	task2 = small3[0] * small3[1] * small3[2]

	fmt.Println("task1: ", task1)
	fmt.Println("task2: ", task2)
}
func mustInt(s string) int {
	i, err := strconv.Atoi(s)
	if err != nil {
		panic(err)
	}
	return i
}
