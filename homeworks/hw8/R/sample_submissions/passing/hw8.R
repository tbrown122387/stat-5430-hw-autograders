# Implement the assignment's folder reader without treating extensions as regex.
readAllData <- function(path, extensions) {
  files <- list.files(path, full.names = TRUE)
  matches <- files[vapply(files, function(file) {
    any(vapply(extensions, function(extension) {
      endsWith(basename(file), extension)
    }, logical(1)))
  }, logical(1))]
  lapply(matches, function(file) {
    if (endsWith(basename(file), ".csv")) {
      read.csv(file, stringsAsFactors = FALSE)
    } else {
      read.table(file, header = TRUE, stringsAsFactors = FALSE)
    }
  })
}

dfList <- readAllData(".", ".csv")
column_means <- lapply(dfList, function(dat) {
  numeric_data <- dat[vapply(dat, is.numeric, logical(1))]
  vapply(numeric_data, mean, numeric(1), na.rm = TRUE)
})
all_means <- do.call(c, column_means)
biggestAve <- max(all_means, na.rm = TRUE)
whichBiggestAve <- names(all_means)[which.max(all_means)]
biggestAve2 <- max(Reduce(c, column_means), na.rm = TRUE)
