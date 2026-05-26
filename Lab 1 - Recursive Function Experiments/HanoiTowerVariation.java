package hanoiTowerVariation;
import java.util.Scanner;

public class HanoiTowerVariation {
	public static void main(String[] Args) {
		Scanner scannerInput = new Scanner(System.in);
		System.out.print("Enter disk number: ");
		int diskNumber = scannerInput.nextInt();
		
		System.out.println("Moves Present are: ");
		presentMoves(diskNumber, 'A', 'C', 'B');
		scannerInput.close(); //closes the scanner
	}
	
	public static void presentMoves(int move, char moveFrom, char moveTo, char auxiliary) {
		if(move== 0) {
			return;
		}
		if(auxiliary != 'B') {
			presentMoves(move - 1, moveFrom, auxiliary, moveTo);
			diskMove(move, moveFrom, moveTo);
			presentMoves(move - 1, auxiliary, moveTo, moveFrom);
		}else {
			presentMoves(move -1, moveFrom, moveTo, auxiliary);
			diskMove(move, moveFrom, auxiliary);
			presentMoves(move-1, moveTo, moveFrom, auxiliary);
			diskMove(move, auxiliary, moveTo);
			presentMoves(move-1, moveFrom, moveTo, auxiliary);
		}
	}
	
	public static void diskMove(int move, char moveFrom, char to) {
		System.out.println("Move disk " + move + " from " + moveFrom + " to " + to);
	}
}
