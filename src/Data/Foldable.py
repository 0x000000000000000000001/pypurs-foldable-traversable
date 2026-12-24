# pypurs: raw
def foldrArray(f):
    def _g1(init):
        def _g2(xs):
            acc = init
            for i in range(len(xs) - 1, -1, -1):
                acc = f(xs[i])(acc)
            return acc

        return _g2

    return _g1


def foldlArray(f):
    def _g1(init):
        def _g2(xs):
            acc = init
            for x in xs:
                acc = f(acc)(x)
            return acc

        return _g2

    return _g1
