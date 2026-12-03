package ir.layer8.vomic

import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

class AudioRecordViewModel : ViewModel() {

    private val _recordingState = MutableStateFlow(false)
    var RecordingState: StateFlow<Boolean> = _recordingState

    private val _isMuted = MutableStateFlow(false)
    val isMuted: StateFlow<Boolean> = _isMuted.asStateFlow()


    fun stopRecordingState() {
        _recordingState.value = false
        _isMuted.value = false
    }

    fun startRecordingState() {
        _recordingState.value = true
    }

    fun toggleMute() {
        _isMuted.value = !_isMuted.value
    }

    fun setMuted(muted: Boolean) {
        _isMuted.value = muted
    }
}