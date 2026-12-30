# Changelog

Only breaking changes are listed. For the rest, see the [releases](https://github.com/alvaroslzar/GRAVITYp/releases).

## [0.2.0] - 2026-12-30

### Breaking changes

- The geometry is passed as a single `CompactObject`, instead of the keyword arguments.
- `compute_optimal_array_steps` and `compute_optimal_array_Npoints` are merged into `compute_optimal_array`.
- The argument `Npoints` of `compute_inner_shadow` is now `samples`.
- Plotting functions return `(fig, ax)` and no longer call `plt.show()`. Their `savepath` argument is removed.
- The `correction` argument is removed from all functions.
- `transfer_function`, and the functions that use it, now raise a `ValueError` for negative impact parameters.
- Internal helper functions are no longer public, and the `utils` module is removed.

### Migration from 0.1.x

**Geometry.** Define a `CompactObject`, or use a predefined one such as `Schwarzschild()`, and pass it where the dictionary was:

```python
# Before
def g_rr(r, M):
    return 1 - 2*M/r

def g_thth(r, dummy):
    return r**2

kwargs = {
    'r_phs': [3.], 'inner_edge': 2.,
    'radial_fun': g_rr, 'radial_params': 1.,
    'areal': g_thth, 'areal_params': None,
}
rr, phi = compute_geodesic(6., **kwargs)
rings = find_rings_list([27**0.5], kwargs)

# After
def g_rr(r, M):
    return 1 - 2*M/r

def g_thth(r):                      # No dummy argument
    return r**2

co = CompactObject(
    r_phs=[3.], inner_edge=2.,
    radial=g_rr, radial_params={'M': 1.},  # Passed by name
    areal=g_thth,
)
rr, phi = compute_geodesic(6., co)
rings = find_rings_list([27**0.5], co)
```

**Plots.** Show or save the figure yourself:

```python
# Before
make_geodesics_plot(bs, **kwargs, savepath='rays.png')

# After
fig, ax = make_geodesics_plot(bs, co)
fig.savefig('rays.png')
plt.show()
```

**Other replacements:**

| 0.1.x | 0.2.0 |
|---|---|
| `compute_optimal_array_steps(bmin, bmax, rings)` | `compute_optimal_array(bmin, bmax, rings, steps=(0.1, 0.01, 0.001))` |
| `compute_optimal_array_Npoints(bmin, bmax, rings)` | `compute_optimal_array(bmin, bmax, rings, Npoints=100)` |
| `compute_inner_shadow(bmin, bmax, Npoints=10, **kwargs)` | `compute_inner_shadow(bmin, bmax, co, samples=10)` |
| `compute_nturns_scalar(b, **kwargs)` | `compute_nturns(b, co)[0]` |
| `potential(r, ...)` | `co.potential(r)` |
| `get_increasing_maxima(r_phs, potential)` | `co.potential_maxima` |
| `redshift(r, radial_fun, radial_params)` | `np.sqrt(co.radial(r))` |

[0.2.0]: https://github.com/alvaroslzar/GRAVITYp/compare/v0.1.3...v0.2.0
