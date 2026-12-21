# Run from 12_fine_mapping after calculate_ldr.sh
library(susieR)
s <- read.delim("sig_locus.tsv")
ids <- readLines("sig_locus.snplist")
raw <- read.table("sig_locus_mt.raw", header = TRUE, check.names = FALSE)
stopifnot(identical(names(raw)[-(1:6)], paste(ids, s$EA, sep = "_")))
G <- as.matrix(raw[, -(1:6)])
for (j in seq_len(ncol(G))) {
    G[is.na(G[, j]), j] <- mean(G[, j], na.rm = TRUE)
}
R <- cor(G)
write.table(R, "sig_locus_mt.ld", row.names = FALSE, col.names = FALSE)
stopifnot(identical(s$SNPID, ids), !anyDuplicated(ids),
          all(dim(R) == length(ids)), all(is.finite(R)), isSymmetric(R, check.attributes = FALSE),
          max(abs(diag(R)-1)) < 1e-6, all(is.finite(s$Z)), all(s$SE > 0),
          all(s$Z * s$BETA >= 0), all(is.finite(s$N)), all(s$N > 2))
dimnames(R) <- list(ids, ids)
# Check the correlation matrix before fitting.
if (min(eigen(R, symmetric = TRUE, only.values = TRUE)$values) < -1e-4)
    stop("Check LD matrix and missingness before fitting")
fit <- function(n) {
    f <- susie_rss(z = s$Z, R = R, n = n, L = 10, estimate_residual_variance = FALSE)
    if (!isTRUE(f$converged)) stop("SuSiE did not converge")
    f
}
n <- median(s$N)
fitted_rss <- fit(n)
results <- data.frame(SNPID = ids, PIP = fitted_rss$pip)
for (size in unique(range(s$N))) {
    delta <- max(abs(fit(size)$pip - results$PIP))
    cat("n =", size, "vs median", n, "max absolute PIP change =", delta, "\n")
}
print(head(results[order(-results$PIP), ]))
print(lapply(fitted_rss$sets$cs, function(index) ids[index]))
write.table(results, "susie_pip.tsv", sep = "\t", quote = FALSE, row.names = FALSE)

# Correction
# 2026-12-21 A02 Aligned effects, odds, frequencies and signed LD to BIM A1.
# 2026-12-21 A16 Rebuilt one locus from the archived GWAS and checked marker order.
# 2026-12-21 A17 Compared median and endpoint sample sizes in SuSiE-RSS.
