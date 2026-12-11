acc = 2026


File.open("t.txt", "r") do |f|
  f.each_line do |line|
    eval(line)
  end
end
puts acc


