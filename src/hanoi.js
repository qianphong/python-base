// function hanoi(n, a, b, c) {
//   if (n === 1) {
//     console.log(`${a} => ${c}`)
//   } else {
//     hanoi(n - 1, a, c, b)
//     console.log(`${a} => ${c}`)
//     hanoi(n - 1, b, a, c)
//   }
// }

// hanoi(5, 'A', 'B', 'C')

const n = 5

const a = Array.from({ length: n }).map((_, i) => i)
a.name = 'A'
const b = []
b.name = 'B'
const c = []
c.name = 'C'

function hanoi(n, a, b, c) {
  if (n === 1) {
    c.unshift(a.shift())
    console.log(`${a.name} => ${c.name}`)
  } else {
    hanoi(n - 1, a, c, b)
    c.unshift(a.shift())
    console.log(`${a.name} => ${c.name}`)
    hanoi(n - 1, b, a, c)
  }
  // console.log(a, b, c)
}

console.log(a, b, c)

hanoi(n, a, b, c)

console.log(a, b, c)
