acc = 415


# File.open("t.txt", "r") do |f|
File.open("test.txt", "r") do |f|
  f.each_line do |line|
    eval(line)
  end
end
puts acc


