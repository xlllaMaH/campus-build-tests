// A small web server used as a test project.
package main

import (
	"fmt"
	"net/http"
	"os"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, _ *http.Request) { fmt.Fprintln(w, "hello") })
	if err := http.ListenAndServe("0.0.0.0:"+os.Getenv("PORT"), nil); err != nil {
		panic(err)
	}
}
// run 1
// run 2
// run 3
// run 4
// run 5
// run 6
// run 7
// run 8
// run 9
// run 10
// run 11
// run 12
// run 13
// run 14
// run 15
// run 16
// run 17
// run 18
// run 19
// run 20
// run 21
// run 22
// run 23
// run 24
// run 25
// run 26
// run 27
// run 28
// run 29
// run 30
