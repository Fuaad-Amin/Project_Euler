# This is a much longer explanation but I really love this puzzle.
# Here is where we use one of my favorite weapons for solving equations
# like these, the Pell equation...
#
# We seek the fundamental positive integer solution to
#
#                   x^2 - ny^2 = 1
#
# for each non-square integer n. Rather than brute-forcing values of x
# and y, we exploit the continued fraction expansion of sqrt(n).
#
# By Lagrange's theorem, the continued fraction expansion of any
# quadratic irrational is eventually periodic. Furthermore, the
# fundamental solution to Pell's equation occurs among the convergent
# of the continued fraction expansion of sqrt(n).
#
# This allows us to find extremely large integer solutions by computing
# successive rational approximations to sqrt(n).


def solve_pell(n):

    # Compute the integer part of sqrt(n), which is also the
    # first coefficient of its continued fraction expansion.
    m0=int(n**0.5)

    # Perfect squares admit no positive integer solutions since
    # x^2 - k^2*y^2 = (x-ky)(x+ky) = 1 implies y = 0.
    if m0*m0==n:
        return 0, 0

    # Initialize the parameters of the continued fraction expansion.
    # Each complete quotient can be represented in the form
    #
    #               (sqrt(n) + m) / d
    #
    # where a is the integer part of this expression.
    m,d,a=0,1,m0

    # Initialize the numerators and denominators of the convergent.
    # The first convergent is p_0/q_0 = a_0/1.
    #
    # The preceding formal convergent has p_-1 = 1 and q_-1 = 0.
    p_minus2,p_minus1=1,m0
    q_minus2,q_minus1=0,1

    # Check whether the initial convergent solves Pell's equation.
    if p_minus1**2-n*q_minus1**2==1:
        return p_minus1, q_minus1

    while True:

        # Compute the next complete quotient by subtracting its
        # integer part, taking the reciprocal, and rationalizing
        # the denominator.
        #
        # This yields the recurrence relations:
        #
        # m_(k+1) = d_k*a_k - m_k
        # d_(k+1) = (n - m_(k+1)^2) / d_k
        # a_(k+1) = floor((sqrt(n) + m_(k+1)) / d_(k+1))
        #
        # Since m and d are integers, the integer part of sqrt(n)
        # is sufficient to compute the next coefficient exactly.
        m=d*a-m
        d=(n-m*m)//d
        a=(m0+m)//d

        # Construct the next convergent p_k/q_k using the standard
        # recurrence relations for continued fractions:
        #
        # p_k = a_k*p_(k-1) + p_(k-2)
        # q_k = a_k*q_(k-1) + q_(k-2)
        #
        # Successive convergent provide increasingly accurate
        # rational approximations to sqrt(n).
        #
        # This is relevant because Pell's equation implies
        #
        # (x/y)^2 - n = 1/y^2,
        #
        # so x/y must be an exceptionally good rational
        # approximation to sqrt(n).
        p=a*p_minus1+p_minus2
        q=a*q_minus1+q_minus2

        # Test whether the current convergent satisfies Pell's equation.
        #
        # If the continued fraction expansion of sqrt(n) has period L,
        # the fundamental solution occurs at convergent L-1 when L is
        # even, or 2L-1 when L is odd (using zero-based indexing).
        #
        # Consequently, this loop is guaranteed to terminate for every
        # positive non-square integer n, and the first solution found
        # is the fundamental solution.
        if p**2-n*q**2==1:
            return p, q

        # Retain the two most recent convergent for the next iteration.
        # This avoids storing the entire continued fraction expansion
        # and requires only a constant number of integer variables.
        p_minus2,p_minus1=p_minus1,p
        q_minus2,q_minus1=q_minus1,q


# Track the value of n producing the largest fundamental solution x.
d=0
m = 0

# Compute and compare the fundamental solutions to Pell's equation
# for each candidate integer.
for i in range(2,1001):
    (x, y) = solve_pell(i)
    if x > m:
        m = x
        d = i

print(d)

# The fundamental solution for n = 661 illustrates how enormous
# solutions to Pell's equation can become, even for relatively
# small values of n, making brute-force enumeration impractical.

# print(solve_pell(661))
# (16421658242965910275055840472270471049, 638728478116949861246791167518480580)