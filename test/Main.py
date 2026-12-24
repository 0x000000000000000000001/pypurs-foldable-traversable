# pypurs: raw
def arrayFrom1UpTo(n):
    return list(range(1, n + 1))


def arrayReplicate(n):
    def _g(x):
        return [x] * max(0, n)

    return _g


def mkNEArray(nothing):
    def _g1(just):
        def _g2(arr):
            return just(arr) if len(arr) > 0 else nothing

        return _g2

    return _g1


def foldMap1NEArray(append):
    def _g1(f):
        def _g2(arr):
            acc = f(arr[0])
            for i in range(1, len(arr)):
                acc = append(acc)(f(arr[i]))
            return acc

        return _g2

    return _g1
