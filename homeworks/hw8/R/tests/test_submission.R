library(testthat)

test_that("readAllData has the requested function signature (visible)", {
  expect_true(is.function(readAllData))
  expect_identical(names(formals(readAllData)), c("path", "extensions"))
})

test_that("readAllData treats extensions literally and accepts a character vector (visible)", {
  fixture_dir <- tempfile("read-all-data-extensions-")
  dir.create(fixture_dir)
  on.exit(unlink(fixture_dir, recursive = TRUE))

  write.csv(data.frame(value = c(1, 2)),
            file.path(fixture_dir, "one.csv"), row.names = FALSE)
  write.table(data.frame(value = c(7, 8)),
              file.path(fixture_dir, "two.txt"), row.names = FALSE,
              quote = FALSE)
  write.csv(data.frame(value = 99),
            file.path(fixture_dir, "backup.csv.bak"), row.names = FALSE)
  write.csv(data.frame(value = 100),
            file.path(fixture_dir, "almostXcsv"), row.names = FALSE)

  result <- readAllData(fixture_dir, c(".csv", ".txt"))

  expect_type(result, "list")
  expect_length(result, 2)
  expect_true(any(vapply(result, function(x) {
    is.numeric(x$value) && length(x$value) == 2 && all(x$value == c(1, 2))
  }, logical(1))))
  expect_true(any(vapply(result, function(x) {
    is.numeric(x$value) && length(x$value) == 2 && all(x$value == c(7, 8))
  }, logical(1))))
})

test_that("readAllData returns a list containing data frames (visible)", {
  fixture_dir <- tempfile("read-all-data-return-")
  dir.create(fixture_dir)
  on.exit(unlink(fixture_dir, recursive = TRUE))
  write.csv(data.frame(value = 3),
            file.path(fixture_dir, "one.csv"), row.names = FALSE)

  result <- readAllData(fixture_dir, ".csv")

  expect_type(result, "list")
  expect_length(result, 1)
  if (length(result) == 1) {
    expect_true(is.data.frame(result[[1]]))
    expect_equal(result[[1]]$value, 3)
  }
})

test_that("dfList contains the four MID data frames (visible)", {
  expect_type(dfList, "list")
  expect_length(dfList, 4)
  expect_true(all(vapply(dfList, is.data.frame, logical(1))))
  expect_true(all(vapply(dfList, nrow, integer(1)) > 0L))

  # The MID codebook uses -9 as a missing-value code, but the assignment
  # doesn't say whether to recode it to NA, so accept either reading.
  normalize_missing_codes <- function(df) {
    df[] <- lapply(df, function(col) {
      if (is.numeric(col)) col[col == -9] <- NA
      col
    })
    df
  }

  expected_files <- c("MIDA 5.0.csv", "MIDB 5.0.csv", "MIDI 5.0.csv", "MIDIP 5.0.csv")
  expected_tables <- lapply(expected_files, function(file) {
    normalize_missing_codes(
      read.csv(testthat::test_path("..", file), stringsAsFactors = FALSE)
    )
  })
  has_expected_table <- vapply(expected_tables, function(expected) {
    any(vapply(dfList, function(actual) {
      isTRUE(all.equal(normalize_missing_codes(actual), expected, check.attributes = FALSE))
    }, logical(1)))
  }, logical(1))
  expect_true(all(has_expected_table))
})

test_that("biggestAve and whichBiggestAve identify the largest column mean", {
  means <- unlist(lapply(dfList, function(dat) {
    numeric_data <- dat[vapply(dat, is.numeric, logical(1))]
    vapply(numeric_data, mean, numeric(1), na.rm = TRUE)
  }), use.names = TRUE)
  means <- means[!is.na(means)]
  skip_if(length(means) == 0, "No numeric column means are available")
  expected <- max(means)
  expected_names <- names(means)[which(means == expected)]

  expect_equal(biggestAve, expected)
  expect_true(whichBiggestAve %in% expected_names)
})

test_that("biggestAve2 matches the Reduce-based largest column mean", {
  means_by_data_set <- lapply(dfList, function(dat) {
    numeric_data <- dat[vapply(dat, is.numeric, logical(1))]
    vapply(numeric_data, mean, numeric(1), na.rm = TRUE)
  })
  means <- unlist(means_by_data_set, use.names = FALSE)
  means <- means[!is.na(means)]
  skip_if(length(means) == 0, "No numeric column means are available")
  expected <- max(means)

  expect_equal(biggestAve2, expected)
})
