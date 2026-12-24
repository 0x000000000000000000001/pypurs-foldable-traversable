# pypurs: raw
def _array1(a):
    return [a]


def _array2(a):
    return lambda b: [a, b]


def _array3(a):
    return lambda b: lambda c: [a, b, c]


def _concat2(xs):
    return lambda ys: xs + ys


def traverseArrayImpl(apply_fn):
    def _g1(map_fn):
        def _g2(pure_fn):
            def _g3(f):
                def _g4(array):
                    def go(bot, top):
                        n = top - bot
                        if n == 0:
                            return pure_fn([])
                        if n == 1:
                            return map_fn(_array1)(f(array[bot]))
                        if n == 2:
                            return apply_fn(map_fn(_array2)(f(array[bot])))(f(array[bot + 1]))
                        if n == 3:
                            return apply_fn(
                                apply_fn(map_fn(_array3)(f(array[bot])))(f(array[bot + 1]))
                            )(f(array[bot + 2]))
                        pivot = bot + (n // 4) * 2
                        return apply_fn(map_fn(_concat2)(go(bot, pivot)))(go(pivot, top))

                    return go(0, len(array))

                return _g4

            return _g3

        return _g2

    return _g1
