def hanoi_solver(total_disks):
    pegs = [list(range(total_disks, 0, -1)), [], []]
    history = []

    def log_position():
        history.append("%s %s %s" % (pegs[0], pegs[1], pegs[2]))
        
    log_position()
    
    def shift_stack(count, src, dest, aux):
        if count <= 0:
            return
            
        shift_stack(count - 1, src, aux, dest)
        
        target_disk = pegs[src].pop()
        pegs[dest].append(target_disk)
        log_position()
        
        shift_stack(count - 1, aux, dest, src)

    shift_stack(total_disks, 0, 2, 1)
    return "\n".join(history)
